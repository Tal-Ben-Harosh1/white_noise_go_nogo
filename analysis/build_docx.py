# -*- coding: utf-8 -*-
"""
Build a clean, native, RTL-Hebrew Microsoft Word (.docx) document directly
using Python's standard library (zipfile) — zero external dependencies,
embeds all 6 high-resolution PNG figures directly inside word/media/.
"""

import os
import struct
import zipfile
from xml.sax.saxutils import escape

BASE_DIR = r"C:\Users\talb\Desktop\experiment_white_noise\actual_experiment\analysis"
FIG_DIR = os.path.join(BASE_DIR, "figures")
OUT_DOCX = os.path.join(BASE_DIR, "מדריך_ניתוח_ותוצאות.docx")

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"


def png_dimensions(path: str):
    """Read (width_px, height_px) from PNG IHDR header."""
    with open(path, "rb") as f:
        header = f.read(24)
    w, h = struct.unpack(">II", header[16:24])
    return w, h


class DocxBuilder:
    def __init__(self):
        self.body_parts = []
        self.images = []  # list of (rid, media_name, filepath)
        self.next_rid = 2  # rId1 reserved for styles.xml
        self.next_docpr = 1

    def _run(self, text, bold=False, italic=False, color=None, size_pt=11, font="Arial", rtl=True):
        rpr = [f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}"/>']
        sz = int(size_pt * 2)
        rpr.append(f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>')
        if bold:
            rpr.append("<w:b/><w:bCs/>")
        if italic:
            rpr.append("<w:i/><w:iCs/>")
        if color:
            rpr.append(f'<w:color w:val="{color}"/>')
        if rtl:
            rpr.append("<w:rtl/>")
        rpr_xml = "<w:rPr>" + "".join(rpr) + "</w:rPr>"
        return f'<w:r>{rpr_xml}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'

    def add_paragraph(self, runs, align="right", space_before=0, space_after=100,
                      line=276, shading=None, right_border=None, rtl=True, keep_next=False, left_indent=0, right_indent=0):
        ppr = []
        if rtl:
            ppr.append("<w:bidi/>")
        if keep_next:
            ppr.append("<w:keepNext/>")
        ppr.append(f'<w:spacing w:before="{space_before}" w:after="{space_after}" w:line="{line}" w:lineRule="auto"/>')
        if left_indent or right_indent:
            ppr.append(f'<w:ind w:left="{left_indent}" w:right="{right_indent}"/>')
        if shading:
            ppr.append(f'<w:shd w:val="clear" w:color="auto" w:fill="{shading}"/>')
        if right_border:
            ppr.append(
                f'<w:pBdr><w:right w:val="single" w:sz="24" w:space="8" w:color="{right_border}"/>'
                f'<w:top w:val="single" w:sz="4" w:space="6" w:color="D5D8DC"/>'
                f'<w:bottom w:val="single" w:sz="4" w:space="6" w:color="D5D8DC"/>'
                f'<w:left w:val="single" w:sz="4" w:space="8" w:color="D5D8DC"/></w:pBdr>'
            )
        ppr.append(f'<w:jc w:val="{align}"/>')
        runs_xml = "".join(runs) if isinstance(runs, list) else self._run(runs, rtl=rtl)
        self.body_parts.append(f'<w:p><w:pPr>{"".join(ppr)}</w:pPr>{runs_xml}</w:p>')

    def add_heading1(self, text):
        self.add_paragraph(
            [self._run(text, bold=True, color="154360", size_pt=14)],
            space_before=240, space_after=100, keep_next=True,
            shading="EBF5FB", right_border="1B4F72"
        )

    def add_heading2(self, text):
        self.add_paragraph(
            [self._run(text, bold=True, color="1F618D", size_pt=12)],
            space_before=180, space_after=70, keep_next=True
        )

    def add_bullet(self, lead_bold, body_text, level=0):
        runs = [self._run("• ", bold=True, color="1F618D")]
        if lead_bold:
            runs.append(self._run(lead_bold, bold=True, color="1F2933"))
        runs.append(self._run(body_text, color="1F2933"))
        self.add_paragraph(runs, space_before=20, space_after=60, right_indent=320 + level * 260)

    def add_callout(self, title, lines, bg="F4F8FB", border="2E86C1"):
        runs = [self._run(title + "\n", bold=True, color="154360", size_pt=11)]
        for i, (lead, txt) in enumerate(lines):
            if lead:
                runs.append(self._run("• " + lead, bold=True, color="1F2933", size_pt=10.5))
                runs.append(self._run(txt, color="1F2933", size_pt=10.5))
            else:
                runs.append(self._run(txt, color="1F2933", size_pt=10.5))
            if i < len(lines) - 1:
                runs.append("<w:r><w:br/></w:r>")
        self.add_paragraph(runs, space_before=100, space_after=140, shading=bg, right_border=border)

    def add_table(self, headers, rows, total_last=False):
        tbl_pr = (
            '<w:tblPr>'
            '<w:bidiVisual/>'
            '<w:tblW w:w="9200" w:type="dxa"/>'
            '<w:jc w:val="center"/>'
            '<w:tblBorders>'
            '<w:top w:val="single" w:sz="6" w:space="0" w:color="1B4F72"/>'
            '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="1B4F72"/>'
            '<w:left w:val="single" w:sz="4" w:space="0" w:color="BDC3C7"/>'
            '<w:right w:val="single" w:sz="4" w:space="0" w:color="BDC3C7"/>'
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="BDC3C7"/>'
            '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="BDC3C7"/>'
            '</w:tblBorders>'
            '<w:tblCellMar>'
            '<w:top w:w="70" w:type="dxa"/><w:bottom w:w="70" w:type="dxa"/>'
            '<w:left w:w="100" w:type="dxa"/><w:right w:w="100" w:type="dxa"/>'
            '</w:tblCellMar>'
            '</w:tblPr>'
        )
        tr_parts = []
        # Header row
        h_cells = []
        for h in headers:
            h_cells.append(
                f'<w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="1B4F72"/></w:tcPr>'
                f'<w:p><w:pPr><w:bidi/><w:jc w:val="center"/><w:spacing w:before="20" w:after="20"/></w:pPr>'
                f'{self._run(h, bold=True, color="FFFFFF", size_pt=10)}</w:p></w:tc>'
            )
        tr_parts.append("<w:tr><w:trPr><w:tblHeader/></w:trPr>" + "".join(h_cells) + "</w:tr>")

        for idx, row in enumerate(rows):
            is_tot = total_last and (idx == len(rows) - 1)
            fill = "EBF5FB" if is_tot else ("F8F9F9" if idx % 2 == 1 else "FFFFFF")
            cells = []
            for c_idx, val in enumerate(row):
                jc = "right" if c_idx == 0 else "center"
                cells.append(
                    f'<w:tc><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>'
                    f'<w:p><w:pPr><w:bidi/><w:jc w:val="{jc}"/><w:spacing w:before="20" w:after="20"/></w:pPr>'
                    f'{self._run(str(val), bold=(is_tot or c_idx == 0), color="1F2933", size_pt=9.8)}</w:p></w:tc>'
                )
            tr_parts.append("<w:tr>" + "".join(cells) + "</w:tr>")

        self.body_parts.append(f'<w:tbl>{tbl_pr}{"".join(tr_parts)}</w:tbl>')
        self.add_paragraph([], space_before=0, space_after=80)

    def add_figure(self, img_path, caption_he, caption_en, max_width_cm=15.8):
        rid = f"rId{self.next_rid}"
        self.next_rid += 1
        media_name = f"image{len(self.images) + 1}.png"
        self.images.append((rid, media_name, img_path))

        w_px, h_px = png_dimensions(img_path)
        cx = int(max_width_cm * 360000)  # 1 cm = 360,000 EMU
        cy = int(cx * (h_px / w_px))
        docpr_id = self.next_docpr
        self.next_docpr += 1

        drawing_xml = (
            f'<w:r><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{docpr_id}" name="{media_name}"/>'
            f'<a:graphic xmlns:a="{A_NS}">'
            f'<a:graphicData uri="{PIC_NS}">'
            f'<pic:pic xmlns:pic="{PIC_NS}">'
            f'<pic:nvPicPr><pic:cNvPr id="{docpr_id}" name="{media_name}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
            f'</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'
        )
        self.add_paragraph([drawing_xml], align="center", space_before=100, space_after=50, keep_next=True, rtl=False)
        self.add_paragraph([self._run(caption_he, color="2C3E50", size_pt=9.5)], align="right", space_before=20, space_after=30)
        self.add_paragraph([self._run(caption_en, italic=True, color="566573", size_pt=9.0, rtl=False)], align="left", space_before=0, space_after=140, rtl=False)

    def save(self, out_path):
        sect_pr = (
            '<w:sectPr>'
            '<w:bidi/>'
            '<w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1247" w:right="1247" w:bottom="1247" w:left="1247" w:header="708" w:footer="708" w:gutter="0"/>'
            '</w:sectPr>'
        )
        document_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}" xmlns:wp="{WP_NS}" xmlns:a="{A_NS}" xmlns:pic="{PIC_NS}">'
            f'<w:body>{"".join(self.body_parts)}{sect_pr}</w:body></w:document>'
        )

        rels_items = [
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
        ]
        for rid, media_name, _ in self.images:
            rels_items.append(
                f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{media_name}"/>'
            )
        doc_rels_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(rels_items)}</Relationships>'
        )

        root_rels_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
            '</Relationships>'
        )

        content_types_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Default Extension="png" ContentType="image/png"/>'
            '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
            '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
            '</Types>'
        )

        styles_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:styles xmlns:w="{W_NS}">'
            '<w:docDefaults><w:rPrDefault><w:rPr>'
            '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>'
            '<w:sz w:val="22"/><w:szCs w:val="22"/>'
            '</w:rPr></w:rPrDefault></w:docDefaults></w:styles>'
        )

        with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("[Content_Types].xml", content_types_xml.encode("utf-8"))
            zf.writestr("_rels/.rels", root_rels_xml.encode("utf-8"))
            zf.writestr("word/document.xml", document_xml.encode("utf-8"))
            zf.writestr("word/_rels/document.xml.rels", doc_rels_xml.encode("utf-8"))
            zf.writestr("word/styles.xml", styles_xml.encode("utf-8"))
            for _, media_name, img_path in self.images:
                zf.write(img_path, f"word/media/{media_name}")


def main():
    doc = DocxBuilder()

    # Title Banner
    doc.add_paragraph(
        [
            doc._run("תיעוד מתודולוגי, עיבוד מקדים ותוצאות הניתוח\n", bold=True, color="154360", size_pt=17),
            doc._run("שאלת המחקר: באיזה אופן גברים ונשים שונים זה מזה ביכולות האינהיביציה שלהם בעת חשיפה לרעש לבן בשתי עוצמות שונות (45 dB מול 65 dB)?\n", bold=True, color="2C3E50", size_pt=10.5),
            doc._run("מגישות: שלי אגייב, מיה אלמוג, טל בן הרוש  |  קבצי עבודה: run_analysis.py, unified_data.xlsx, excluded_go_rt_trials.csv", color="566573", size_pt=9.8),
        ],
        space_before=0, space_after=180, shading="EBF5FB", right_border="1B4F72"
    )

    # Section 1
    doc.add_heading1("1. משתתפים ומבנה המדגם (Methods — 2.1)")
    doc.add_bullet("מספר משתתפים שנאספו ונכללו בניתוח: ", "N = 22 (אף משתתף לא הוצא מהניתוח; המספר 010 דולג במספור בלבד).")
    doc.add_bullet("נשים (n = 12): ", "7 התחילו ב-45 dB (סדר 45→65), ו-5 התחילו ב-65 dB (סדר 65→45).")
    doc.add_bullet("גברים (n = 10): ", "5 התחילו ב-45 dB (סדר 45→65), ו-5 התחילו ב-65 dB (סדר 65→45).")
    doc.add_bullet("מבנה הנתונים: ", "240 טריאלים תקינים לכל משתתף (120 בכל בלוק: 96 גירויי Go [80%] ו-24 גירויי No-Go [20%]), ובסך הכול 5,280 טריאלים.")
    doc.add_bullet("בדיקת תקינות ברמת המשתתף: ", "דיוק ב-Go נע בין 94.3% ל-100% (ממוצע כולל 99.3%, 29 פספוסים מתוך 4,224 טריאלי Go); דיוק ב-No-Go נע בין 60.4% ל-97.9% (ממוצע 79.5%) — כלל המשתתפים הבינו את המטלה ולא נוצר אפקט תקרה/רצפה ב-No-Go.")

    # Section 2
    doc.add_heading1("2. עיבוד מקדים וכללי סינון נתונים חריגים (Methods — 2.3)")
    doc.add_bullet("גיבוי וניקוי טכני: ", "הקבצים הגולמיים בתיקיית data נשמרו ללא שינוי. מקובצי clean-data הוסרו שלבי ההוראות, האימון (16 טריאלים), הספירה לאחור ושורות ההפרדה הריקות שבין בלוק 1 ל-2.")
    doc.add_bullet("סינון פיזיולוגי תחתון ל-Go RT (RT < 150 ms): ", "לפי Luce (1986), הגבול הנוירו-פיזיולוגי המינימלי לזיהוי גירוי חזותי וביצוע תגובה מוטורית פשוטה הוא כ-100 ms. מכיוון שבמטלת Go/No-Go נדרש גם לזהות שיש גירוי וגם לזהות את סוג הגירוי (O מול X) לפני הלחיצה, נקבע סף פיזיולוגי תחתון של 150 ms להסרת לחיצות ניחוש מקדימות (Whelan, 2008; Ratcliff, 1993).")
    doc.add_bullet("אימות אמפירי בנתונים ('פער טבעי'): ", "מתוך 4,195 טריאלי Go נכונים נמצאו 6 טריאלים מתחת ל-100 ms (המהיר ביותר 11.4 ms), עוד 4 טריאלים בין 101–147 ms, ואף לא טריאל אחד בין 147 ms ל-170 ms — פער טבעי המאשר כי 150 ms הוא סף מדויק ונקי.")
    doc.add_bullet("היקף ההסרה: ", "הוסרו 10 טריאלי Go בלבד מתוך 4,195 (0.24%), ונותרו 4,185 טריאלים תקינים (יומן מלא ב-excluded_go_rt_trials.csv). לא בוצע חיתוך זנב עליון (מקסימום 1,087 ms, בתוך חלון התגובה) כדי לא להסיר הסחות דעת אמיתיות מרעש.")
    doc.add_bullet("שמירת כלל טריאלי ה-No-Go (N = 1,056, כולל 216 שגיאות): ", "נבדקו 2 לחיצות שגויות מתחת ל-150 ms (שתיהן אצל נבדק 11, בלוק 2, 45 dB, ב-94 ms ו-109 ms). בדיקת הטריאל הקודם הראתה שבשני המקרים הוא כבר הגיב כרגיל ל-O הקודם (305 ms ו-271 ms), ולכן מדובר בלחיצות ניחוש אימפולסיביות המייצגות כישלון אינהיביציה אמיתי — והן הושארו בניתוח.")

    # Callout: QQ-Plot & Shapiro-Wilk
    doc.add_callout(
        "הסבר מקדים: בדיקת הנחת הנורמליות — QQ-Plot ומבחן Shapiro-Wilk (איור 0, פאנלים B–C)",
        [
            ("למה בודקים? ", "לפני שמריצים מבחנים פרמטריים כמו ANOVA או t-test, יש לוודא שהשאריות (או ההפרשים בין תנאים מזווגים) מתפלגות בקירוב נורמלית."),
            ("QQ-Plot (Quantile–Quantile Plot): ", "בדיקה ויזואלית שבה כל נקודה כחולה מייצגת משתתף אחד (N = 22), מסודרים מהנמוך לגבוה. ציר X מציג את האחוזונים התיאורטיים של התפלגות נורמלית מושלמת (Theoretical Quantiles), וציר Y מציג את השאריות האמיתיות במדגם (Sample Residuals). כשהנקודות יושבות קרוב לקו האדום הישר — ההתפלגות נורמלית; עקמומיות חזקה הרחק מהקו מעידה על הפרת נורמליות."),
            ("מבחן Shapiro-Wilk: ", "בדיקה סטטיסטית לנורמליות שבה השערת האפס (H0) היא 'ההתפלגות נורמלית'. לכן — הפוך ממבחני השערות רגילים — כאן רוצים p > 0.05 (לא דוחים את הנחת הנורמליות). אם p <= 0.05, ההנחה מופרת ומאמתים במבחן לא-פרמטרי (Wilcoxon לתלויים, Mann-Whitney לבלתי תלויים)."),
            ("בנתונים שלנו: ", "בשתי האנליזות המרכזיות הנקודות צמודות לקו האדום ומבחן Shapiro-Wilk תקין — דיוק No-Go (W = 0.974, p = .795) ו-Go RT (W = 0.936, p = .165) — ולכן הנחת הנורמליות ל-ANOVA מתקיימת היטב."),
        ],
        bg="F4F8FB", border="2E86C1"
    )

    doc.add_figure(
        os.path.join(FIG_DIR, "fig0_preprocessing_and_assumptions.png"),
        "איור 0: (A) התפלגות זמני התגובה ב-Go, סימון 10 הטריאלים שהוסרו מתחת לסף 150 ms (משולשים אדומים + חלון זום 0–215 ms) והפער הטבעי (147–170 ms); (B–C) גרפי QQ-plot לבדיקת נורמליות השאריות בדיוק No-Go (p = .795) וב-Go RT (p = .165).",
        "Figure 0: (A) Go RT distribution with the 150 ms physiological cutoff, zoom inset (0–215 ms) highlighting the 10 excluded trials and natural 147–170 ms gap; (B–C) Normality QQ-plots of within-subject residuals for No-Go accuracy and Go RT."
    )

    # Section 3
    doc.add_heading1("3. הצדקה מדעית וסטטיסטית לאנליזות (Methods — 2.4)")
    doc.add_table(
        ["אנליזה", "המדד וההשוואה", "המבחן הסטטיסטי", "נימוק מחקרי ומתודולוגי"],
        [
            ["מתוכננת 1 (השערות 1–3)", "דיוק No-Go (%) — רעש × מין", "2×2 Mixed ANOVA + אימות לא-פרמטרי", "המדד הישיר לאינהיביציית תגובה תחת 80% Go (Wessel, 2018; Sjoberg & Cole, 2018) ולמודל MBA (Sikström & Söderlund, 2007). מונע ריבוי השוואות ובוחן אינטראקציה."],
            ["מתוכננת 2 (השערות 1–3)", "זמן תגובה Go RT (מ\"ש) — רעש × מין", "2×2 Mixed ANOVA + אימות לא-פרמטרי", "מודד מהירות עיבוד ומוכנות מוטורית, שולל שדיוק הושג רק מהאטה, ובוחן היעדר הבדלי מין ב-Go (Sjoberg & Cole, 2018)."],
            ["מתוכננת 3 (מנגנון)", "קורלציה Go RT <-> דיוק No-Go", "Pearson r & Spearman rho", "בודק Speed–Accuracy Trade-off (כללי, לפי מין ולפי עוצמת רעש) כדי לזהות הבדלי אסטרטגיה."],
            ["בקרה 4 (אקספלורטורית)", "עייפות (Block 1 vs 2) וסדר התחלה (45 vs 65)", "Paired / Indep. t + 2×2 Order×Noise ANOVA", "בדיקת עייפות בין-בלוקית ושאריות חשיפה (Carryover) לאימות ה-Counterbalancing."],
            ["אקספלורטורית 5 (אפקט רצף)", "Go אחרי No-Go מול אחרי Go (+ אחרי טעות/הצלחה)", "Paired t-test + Wilcoxon", "בודק השפעת הטריאל הקודם ומפריד בין Post-Inhibition Slowing לבין Post-Error Slowing (Danielmeier & Ullsperger, 2011)."],
        ]
    )

    # In-depth explanation for each row in Section 3 (aligned with Section 2.4 of report guidelines)
    doc.add_heading2("פירוט והצדקה מעמיקה לכל אנליזה (תואם לסעיף 2.4 בהנחיות הדו\"ח)")

    deep_justifications = [
        (
            "1. אנליזה מתוכננת 1 — דיוק במטלת No-Go (2×2 Mixed ANOVA: רעש × מין)",
            [
                ("מטרת האנליזה וההשערות: ", "בוחנת ישירות את שלוש ההשערות המרכזיות של המחקר: (א) אפקט עיקרי לרעש — ביצוע טוב יותר ב-45 dB לעומת 65 dB לפי מודל ה-MBA ועקומת ה-U ההפוכה (Sikström & Söderlund, 2007); (ב) אפקט עיקרי למין — אינהיביציה גבוהה יותר אצל נשים לעומת גברים (Sjoberg & Cole, 2018); (ג) אינטראקציה — פער גדול יותר לטובת נשים ב-45 dB המצטמצם ב-65 dB."),
                ("המדדים וההשוואות: ", "אחוז העצירה הנכונה בגירויי No-Go (משלים ל-% Commission Errors) לכל משתתף בכל תנאי רעש. שיעור גבוה של גירויי Go (80%) יוצר נטייה מוטורית אוטומטית (prepotent motor response), ולכן יכולת הבלימה ב-X היא המדד התקף והישיר ביותר לאינהיביציית תגובה (Wessel, 2018)."),
                ("הנימוק למבחן ולהנחות: ", "מערך המחקר משלב גורם תוך-נבדקי (עוצמת רעש, 2 רמות) וגורם בין-נבדקי (מין, 2 רמות), ולכן 2×2 Mixed ANOVA הוא המבחן המתאים ביותר. הוא מונע ניפוח שגיאה מסוג I (בניגוד לביצוע מספר מבחני t נפרדים) ומאפשר לבחון אינטראקציה. כדוריות (Sphericity) מתקיימת אוטומטית (2 רמות בלבד). נבדקו נורמליות השאריות והתאים (Shapiro-Wilk + QQ-Plot) ושוויון שונויות (Levene); מאחר ש-Levene נמצא מובהק ב-45 dB, בוצע אימות מקביל במבחנים לא-פרמטריים (Wilcoxon, Mann-Whitney U) ודווחו גדלי אפקט (ηp², ωp²)."),
            ],
        ),
        (
            "2. אנליזה מתוכננת 2 — זמן תגובה במטלת Go (2×2 Mixed ANOVA: רעש × מין)",
            [
                ("מטרת האנליזה וההשערות: ", "בודקת האם עוצמת הרעש, המין או האינטראקציה ביניהם משפיעים על מהירות העיבוד והתגובה המוטורית. בנוסף, היא בודקת את ממצא Sjoberg & Cole (2018) להיעדר הבדלי מין משמעותיים במטלת ה-Go, וחיונית לשלילת הסבר חלופי שלפיו דיוק גבוה יותר ב-No-Go הושג רק באמצעות האטה מכוונת."),
                ("המדדים וההשוואות: ", "ממוצע זמן התגובה (במ\"ש) בטריאלי Go נכונים בלבד לאחר הסינון הפיזיולוגי (RT >= 150 ms), מושווה בין 45 dB ל-65 dB (תוך-נבדקי) ובין נשים לגברים (בין-נבדקי)."),
                ("הנימוק למבחן ולהנחות: ", "2×2 Mixed ANOVA נבחר מאותם שיקולי מערך משולב, מניעת ריבוי השוואות ובדיקת אינטראקציה. נבדקו Shapiro-Wilk + QQ-Plot (שאריות תקינות; תא אחד סטה קלות p = .041) ו-Levene (תקין בשני התנאים), וצורף אימות לא-פרמטרי מלא (Wilcoxon, Mann-Whitney) לצד גדלי אפקט."),
            ],
        ),
        (
            "3. אנליזה מתוכננת 3 — קורלציית מהירות–דיוק (Pearson r ו-Spearman rho)",
            [
                ("מטרת האנליזה: ", "לבחון את המנגנון האסטרטגי של Speed–Accuracy Trade-off — האם משתתפים שמצליחים לעצור טוב יותר ב-X עושים זאת במחיר של תגובה איטית יותר ב-O, והאם אסטרטגיה זו שונה בין נשים לגברים או משתנה תחת רעש חזק (65 dB) לעומת מתון (45 dB)."),
                ("המדדים וההשוואות: ", "קשר בין שני משתנים כמותיים רציפים ברמת המשתתף: ממוצע Go RT (מ\"ש) מול אחוז הדיוק ב-No-Go (%) — בכלל המדגם (N=22), בנפרד ב-45 dB וב-65 dB, ובנפרד אצל נשים (n=12) וגברים (n=10)."),
                ("הנימוק למבחן ולהנחות: ", "לבדיקת קשר בין שני משתנים כמותיים נבחר מתאם Pearson (לקשר ליניארי, לאחר בדיקת ליניאריות ב-Scatter plot ונורמליות ב-Shapiro-Wilk — כולם p > .07), ולצדו מתאם Spearman (לא-פרמטרי המבוסס על דירוגים ועמיד יותר לערכים קיצוניים במדגמים קטנים). גודל האפקט מדווח ישירות דרך |r| ושיעור השונות המוסברת r²."),
            ],
        ),
        (
            "4. אנליזת בקרה אקספלורטורית 4 — עייפות בין בלוקים וסדר התחלה",
            [
                ("מטרת האנליזה: ", "בקרה מתודולוגית על מערך המדידות החוזרות: לבדוק האם עייפות מצטברת מבלוק 1 לבלוק 2, או אפקט שארית (Carryover) מהתחלה ברעש חזק (65 dB) לעומת מתון (45 dB), השפיעו על הביצוע ומיסכו את אפקט הרעש."),
                ("המדדים וההשוואות: ", "(א) עייפות: השוואת בלוק 1 מול בלוק 2 (מזווג) בדיוק No-Go וב-Go RT; (ב) סדר התחלה: השוואת קבוצת 45_first (n=12) מול קבוצת 65_first (n=10) בביצוע הכולל ובאינטראקציה עם עוצמת הרעש."),
                ("הנימוק למבחן ולהנחות: ", "להשוואת בלוק 1 מול 2 (2 מדידות תלויות) נבחר Paired t-test (+ Cohen's dz); בשל סטייה גבולית מנורמליות בהפרשי דיוק No-Go (Shapiro p = .049) צורף גם Wilcoxon signed-rank. להשוואת סדר ההתחלה (2 קבוצות בלתי תלויות) נבחר Independent t-test (נורמליות ושוויון שונויות Levene תקינים, עם אימות Welch ו-Mann-Whitney U + Cohen's d) וכן 2×2 Mixed ANOVA (Order × Noise) לזיהוי אינטראקציית שארית."),
            ],
        ),
        (
            "5. אנליזה אקספלורטורית 5 — אפקט רצף (Go אחרי No-Go מול אחרי Go)",
            [
                ("מטרת האנליזה: ", "בחינת התאמה קוגניטיבית ברמת הטריאל הבודד (Trial-to-trial): האם גירוי בלימה (X) מאט את התגובה בגירוי ה-Go שמופיע מיד אחריו, והאם ההאטה נובעת מעצם הבלימה המוצלחת (Post-Inhibition Slowing) או מתגובת זהירות לאחר טעות (Post-Error Slowing; Danielmeier & Ullsperger, 2011)."),
                ("המדדים וההשוואות: ", "ממוצע Go RT (מ\"ש, טריאלים נכונים >= 150 ms, ללא טריאל 0 בכל בלוק) עבור Go אחרי Go, מול Go אחרי No-Go כללי, ופיצול ל-Go אחרי עצירה נכונה (Post-Correct) מול אחרי טעות עצירה (Post-Error). כל 22 המשתתפים נכללו בכל קטגוריה."),
                ("הנימוק למבחן ולהנחות: ", "מאחר שכל משתתף מושווה לעצמו בין סוגי הטריאל הקודם (מדגמים תלויים), נבחר Paired t-test (+ Cohen's dz). כיוון שבבדיקת Shapiro-Wilk נמצאה הפרת נורמליות בהפרשים (p = .002 ו-p = .004), המבחן הלא-פרמטרי Wilcoxon signed-rank דווח לצדו כמבחן הקובע. בנוסף נבדקה ב-2×2 Mixed ANOVA השאלה האם גודל ההאטה תלוי ברעש או במין."),
            ],
        ),
    ]

    for title, bullets in deep_justifications:
        doc.add_callout(title, bullets, bg="F8F9F9", border="2E86C1")

    # Section 4: Descriptive Tables
    doc.add_heading1("4. תוצאות — סטטיסטיקה תיאורית ומבחנים (Results)")
    doc.add_heading2("טבלה 1: דיוק במטלת No-Go (%) — ממוצע ± סטיית תקן (וחציון)")
    doc.add_table(
        ["קבוצה", "n", "רעש מתון (45 dB)", "רעש חזק (65 dB)", "הפרש (45 − 65)"],
        [
            ["נשים (Female)", "12", "82.64 ± 8.11% (81.25%)", "79.17 ± 13.99% (77.08%)", "+3.47%"],
            ["גברים (Male)", "10", "75.42 ± 14.36% (75.00%)", "80.42 ± 14.97% (83.33%)", "-5.00%"],
            ["סה\"כ (Total)", "22", "79.36 ± 11.68% (79.17%)", "79.73 ± 14.10% (79.17%)", "-0.38%"],
        ],
        total_last=True
    )

    doc.add_heading2("טבלה 2: זמן תגובה במטלת Go (מ\"ש, RT >= 150 ms) — ממוצע ± סטיית תקן (וחציון)")
    doc.add_table(
        ["קבוצה", "n", "רעש מתון (45 dB)", "רעש חזק (65 dB)", "הפרש (65 − 45)"],
        [
            ["נשים (Female)", "12", "342.9 ± 51.0 ms (333.2)", "337.8 ± 51.4 ms (327.8)", "-5.1 ms"],
            ["גברים (Male)", "10", "329.9 ± 39.2 ms (320.6)", "334.8 ± 42.8 ms (321.3)", "+4.9 ms"],
            ["סה\"כ (Total)", "22", "337.0 ± 45.4 ms (328.6)", "336.4 ± 46.6 ms (326.9)", "-0.6 ms"],
        ],
        total_last=True
    )
    doc.add_paragraph(
        [doc._run("הערה על דיוק Go (מדד תקינות): נשים 98.96 ± 2.13% ב-45 dB ו-99.05 ± 1.57% ב-65 dB; גברים 99.58 ± 0.73% ב-45 dB ו-99.79 ± 0.44% ב-65 dB (אפקט תקרה של ~99.3%).", italic=True, color="566573", size_pt=9.8)],
        space_after=120
    )

    # Analysis 1
    doc.add_heading2("אנליזה 1: דיוק ב-No-Go (אינהיביציית תגובה) — לא מובהק")
    doc.add_bullet("בדיקת הנחות: ", "נורמליות תקינה בכל 4 התאים (Shapiro-Wilk p >= .071) ובשאריות (p = .795 ו-p = .422). מבחן Levene לשוויון שונויות היה מובהק ב-45 dB (F = 5.10, p = .035) ולא מובהק ב-65 dB (p = .585); אימות לא-פרמטרי אישר תוצאות זהות.")
    doc.add_bullet("אפקט עיקרי לרעש: ", "לא מובהק — F(1, 20) = 0.07, p = .801, ηp² = .003, ωp² = .000 (Wilcoxon W = 81.0, p = .844).")
    doc.add_bullet("אפקט עיקרי למין: ", "לא מובהק — F(1, 20) = 0.41, p = .531, ηp² = .020, ωp² = .000 (Mann-Whitney U = 70.0, p = .530).")
    doc.add_bullet("אינטראקציה (רעש × מין): ", "לא מובהקת סטטיסטית אך עם גודל אפקט תיאורי בינוני — F(1, 20) = 2.00, p = .172, ηp² = .091, ωp² = .044. ב-45 dB נשים הובילו ב-+7.22% (82.6% מול 75.4%, d = 0.64, p = .153), וב-65 dB הפער נעלם (79.2% מול 80.4%, d = -0.09, p = .842) — דפוס התואם לכיוון השערה 3.")
    doc.add_figure(
        os.path.join(FIG_DIR, "fig1_nogo_accuracy_2x2.png"),
        "איור 1: יכולת אינהיביציה (אחוז דיוק ב-No-Go) כתלות בעוצמת הרעש הלבן ובמין (נשים n=12, גברים n=10). (A) גרף אינטראקציה (ממוצע ± SEM); (B) תרשים Double Connected Scatter המציג את מסלולי המשתתפים.",
        "Figure 1: Response inhibition (No-Go accuracy %) by white noise level (45 vs. 65 dB) and gender. (A) 2x2 interaction plot (Mean +/- SEM); (B) Double connected scatter of individual trajectories."
    )

    # Analysis 2
    doc.add_heading2("אנליזה 2: זמן תגובה ב-Go (Go RT) — לא מובהק")
    doc.add_bullet("בדיקת הנחות: ", "שאריות נורמליות (Shapiro-Wilk p = .165 ו-p = .492; תא גברים ב-65 dB סטה קלות p = .041 ואומת לא-פרמטרית). Levene תקין (p = .346 ב-45 dB; p = .418 ב-65 dB).")
    doc.add_bullet("תוצאות ANOVA: ", "אפקט רעש: F(1, 20) = 0.001, p = .980, ηp² < .001 (Wilcoxon p = 1.000); אפקט מין: F(1, 20) = 0.16, p = .691, ηp² = .008 (Mann-Whitney p = .531); אינטראקציה: F(1, 20) = 1.91, p = .182, ηp² = .087.")
    doc.add_figure(
        os.path.join(FIG_DIR, "fig2_go_rt_2x2.png"),
        "איור 2: זמן תגובה ממוצע במטלת Go (מ\"ש, טריאלים נכונים עם RT >= 150 ms) לפי עוצמת רעש ומין. (A) גרף אינטראקציה (ממוצע ± SEM); (B) נתונים ברמת המשתתף.",
        "Figure 2: Mean Go reaction time (ms, correct trials with RT >= 150 ms) by noise level and gender. (A) 2x2 interaction plot (Mean +/- SEM); (B) Individual participant trajectories."
    )

    # Analysis 3
    doc.add_heading2("אנליזה 3: קורלציית מהירות-דיוק (Speed–Accuracy Trade-off) — ממצאים מובהקים!")
    doc.add_callout(
        "עיקרי הממצאים באנליזה 3 (כל המשתנים נורמליים, Shapiro-Wilk p > .07):",
        [
            ("כלל המדגם (N = 22): ", "Spearman rho = .47, p = .027 (מובהק!) | Pearson r = .40, r² = .16, p = .068 (גבולי)."),
            ("לפי עוצמת רעש: ", "ב-45 dB נמצא קשר חיובי מובהק (Pearson r = .43, r² = .19, p = .044; Spearman rho = .52, p = .012), ואילו ב-65 dB הקשר נחלש ואינו מובהק (r = .31, p = .164)."),
            ("לפי מין (ממצא מרכזי): ", "אצל גברים (n = 10) קיים Speed–Accuracy Trade-off חזק ומובהק (Pearson r = .68, r² = .47, p = .029; Spearman rho = .61, p = .062 — 47% מהשונות בדיוק מוסברת ע\"י המהירות). אצל נשים (n = 12) אין קשר כזה (r = .12, p = .721) — נשים שמרו על אינהיביציה יציבה גם בתגובות מהירות."),
        ],
        bg="EAFAF1", border="1E8449"
    )
    doc.add_figure(
        os.path.join(FIG_DIR, "fig3_speed_accuracy_correlation.png"),
        "איור 3: קשר ליניארי בין זמן תגובה ממוצע ב-Go לבין אחוז הדיוק ב-No-Go לפי מין (A; מובהק אצל גברים, r = .68, p = .029) ולפי עוצמת רעש (B; מובהק ב-45 dB, r = .43, p = .044).",
        "Figure 3: Speed-Accuracy Trade-off correlations between mean Go RT (ms) and No-Go accuracy (%) grouped by gender (A) and white noise level (B), with linear regression lines."
    )

    # Analysis 4
    doc.add_heading2("אנליזת בקרה 4: עייפות וסדר התחלה — ממצאים מובהקים (מפתח לדיון!)")
    doc.add_callout(
        "עיקרי הממצאים באנליזת בקרה 4:",
        [
            ("עייפות (Block 1 מול Block 2): ", "דיוק No-Go ירד בצורה מובהקת מ-82.58 ± 11.69% בבלוק 1 ל-76.52 ± 13.40% בבלוק 2 (ירידה של -6.06%): Paired t(21) = 2.20, p = .039, dz = 0.47 (Shapiro p = .049; Wilcoxon W = 44.0, p = .070). ב-Go RT לא היה שינוי (337.7 מול 335.8 ms, p = .611)."),
            ("סדר התחלה (45 dB ראשון [n=12] מול 65 dB ראשון [n=10]): ", "כל ההנחות תקינות (Shapiro p > .08, Levene p >= .70). מי שהתחילו ב-45 dB השיגו דיוק No-Go כולל גבוה ב-+9.48% (83.85 ± 9.49% מול 74.38 ± 10.35%): Independent t(20) = 2.24, p = .037, Cohen's d = 0.96 (Mann-Whitney U = 93.0, p = .032)."),
            ("אינטראקציה 2×2 (Order × Noise) על דיוק No-Go: ", "אפקט עיקרי מובהק לסדר (F(1, 20) = 5.01, p = .037, ηp² = .200) ואינטראקציה מובהקת (F(1, 20) = 4.74, p = .042, ηp² = .192). קבוצת 45→65 התחילה ב-86.5% וירדה ל-81.3%, בעוד קבוצת 65→45 התחילה ב-77.9% וירדה עוד יותר ל-70.8% בבלוק השני (הפרש ב-45 dB: t(20) = 4.17, p = .0005, d = 1.79)."),
            ("משמעות מתודולוגית לדיון: ", "עייפות בבלוק 2 ושארית (Carryover) מהתחלה ברעש חזק (65 dB) — שהפסקת 30 שניות לא הספיקה לבטל — מיסכו את היתרון של 45 dB בניתוח המשולב (אף שבבלוק 1 בלבד קבוצת 45 dB הובילה ב-+8.5%). בניסוי המשך מומלץ להאריך את ההפסקה או להשתמש במערך בין-נבדקי."),
        ],
        bg="FEF9E7", border="B7950B"
    )
    doc.add_figure(
        os.path.join(FIG_DIR, "fig4_fatigue_and_order.png"),
        "איור 4: אנליזות בקרה לעייפות וסדר התחלה. (A–B) השוואת בלוק 1 מול בלוק 2 בדיוק No-Go (p = .039) וב-Go RT (p = .611); (C) אינטראקציה מובהקת בין סדר התחלה לעוצמת רעש בדיוק No-Go (p = .042). פסי שגיאה: ±SEM.",
        "Figure 4: Control analyses for block fatigue (A-B) and starting order x noise interaction on No-Go accuracy (C; Mean +/- SEM)."
    )

    # Analysis 5
    doc.add_heading2("אנליזה אקספלורטורית 5: Go מיד אחרי No-Go לעומת אחרי Go — Post-Error Slowing מובהק!")
    doc.add_callout(
        "עיקרי הממצאים באנליזה 5 (N = 22):",
        [
            ("כלל טריאלי Go אחרי No-Go מול אחרי Go: ", "346.1 ± 56.7 ms מול 334.1 ± 44.5 ms (האטה של +12.0 ms) — מגמה לא מובהקת כשמאחדים עצירות נכונות ושגויות (t(21) = 1.71, p = .101, dz = 0.37; Shapiro p = .002; Wilcoxon W = 79.0, p = .129)."),
            ("פיצול — אחרי עצירה נכונה מול אחרי Go: ", "344.7 ± 56.1 ms מול 334.1 ms (Δ = +10.7 ms) — לא מובהק (t(21) = 1.51, p = .147; Wilcoxon p = .248)."),
            ("פיצול — אחרי טעות ב-X (Post-Error Slowing) מול אחרי Go: ", "362.5 ± 75.0 ms מול 334.1 ms — האטה מובהקת של +28.4 ± 48.7 ms! Paired t(21) = 2.73, p = .012, dz = 0.58 | Wilcoxon W = 41.0, p = .0042 (אפקט בינוני-גדול)."),
            ("אחרי טעות מול אחרי עצירה נכונה: ", "Δ = +17.8 ms (Shapiro p = .564), Paired t(21) = 2.45, p = .023, dz = 0.52 (Wilcoxon p = .054). ההאטה הייתה יציבה בשני תנאי הרעש (p = .476) ובשני המינים (p = .452), בהתאם לספרות Post-Error Slowing (Danielmeier & Ullsperger, 2011)."),
        ],
        bg="EAFAF1", border="1E8449"
    )
    doc.add_figure(
        os.path.join(FIG_DIR, "fig5_sequential_post_nogo.png"),
        "איור 5: השפעת הטריאל הקודם על Go RT. (A) Go אחרי Go מול Go אחרי No-Go (+12.0 ms, לא מובהק); (B) פיצול החושף Post-Error Slowing מובהק של +28.4 ms מיד לאחר טעות ב-X (p = .012, Wilcoxon p = .004; ממוצע ± SEM ונקודות משתתפים).",
        "Figure 5: Sequential effect of preceding trial type on Go RT. (A) Go after Go vs. Go after No-Go; (B) Breakdown showing significant Post-Error Slowing after No-Go commission errors (+28.4 ms, p = .012, Wilcoxon p = .004; Mean +/- SEM with individual points)."
    )

    # Section 5: References
    doc.add_heading1("5. רשימת מקורות מאומתת (References)")
    refs = [
        "Berger, A., & Kiefer, M. (2021). Comparison of different response time outlier exclusion methods: A simulation study. Frontiers in Psychology, 12, 675558. https://doi.org/10.3389/fpsyg.2021.675558",
        "Danielmeier, C., & Ullsperger, M. (2011). Post-error adjustments. Frontiers in Psychology, 2, 233. https://doi.org/10.3389/fpsyg.2011.00233",
        "Luce, R. D. (1986). Response times: Their role in inferring elementary mental organization. Oxford University Press.",
        "Ratcliff, R. (1993). Methods for dealing with reaction time outliers. Psychological Bulletin, 114(3), 510–532. https://doi.org/10.1037/0033-2909.114.3.510",
        "Sikström, S., & Söderlund, G. (2007). Stimulus-dependent dopamine release in attention-deficit/hyperactivity disorder. Psychological Review, 114(4), 1047–1075. https://doi.org/10.1037/0033-295X.114.4.1047",
        "Sjoberg, E. A., & Cole, G. G. (2018). Sex differences on the Go/No-Go test of inhibition. Archives of Sexual Behavior, 47(2), 537–542. https://doi.org/10.1007/s10508-017-1010-9",
        "Söderlund, G. B., Sikström, S., Loftesnes, J. M., & Sonuga-Barke, E. J. (2010). The effects of background white noise on memory performance in inattentive school children. Behavioral and Brain Functions, 6, 55. https://doi.org/10.1186/1744-9081-6-55",
        "Wessel, J. R. (2018). Prepotent motor activity and inhibitory control demands in different variants of the go/no-go paradigm. Psychophysiology, 55(3), e12871. https://doi.org/10.1111/psyp.12871",
        "Whelan, R. (2008). Effective analysis of reaction time data. The Psychological Record, 58(3), 475–482. https://doi.org/10.1007/BF03395630",
    ]
    for r in refs:
        doc.add_paragraph(
            [doc._run(r, color="1F2933", size_pt=9.5, rtl=False)],
            align="left", space_before=0, space_after=60, left_indent=360, rtl=False
        )

    try:
        doc.save(OUT_DOCX)
        saved_path = OUT_DOCX
    except PermissionError:
        saved_path = OUT_DOCX.replace(".docx", "_v2.docx")
        doc.save(saved_path)
    print(f"SAVED DOCX: {saved_path} ({os.path.getsize(saved_path):,} bytes, {len(doc.images)} embedded figures)")


if __name__ == "__main__":
    main()
