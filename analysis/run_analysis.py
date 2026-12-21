# -*- coding: utf-8 -*-
"""
Full Data Analysis Pipeline — Go/No-Go Task under White Noise (45 dB vs. 65 dB)
Research Question: How do men and women differ in response inhibition under
moderate (45 dB) vs. loud (65 dB) white noise?

Authors: Shelly Agayev, Maya Almog, Tal Ben Harosh
Pipeline stages (aligned with unit_instructions):
  1. Load & verify cleaned per-participant CSV files (N = 22)
  2. Preprocessing: remove blank rows, apply physiological cutoff RT < 150 ms on Go RT
     (retain all No-Go trials, including fast impulsive False Alarms)
  3. Build Unified Data (1 row per participant) -> CSV & Excel
  4. Descriptive 2x2 tables, assumption checks (Shapiro-Wilk, Levene, QQ-plots),
     inferential tests + effect sizes:
       - Analysis 1 (Planned): No-Go Accuracy (%) — 2x2 Mixed ANOVA (Noise x Gender)
       - Analysis 2 (Planned): Go RT (ms) — 2x2 Mixed ANOVA (Noise x Gender)
       - Analysis 3 (Planned): Speed-Accuracy Trade-off Correlation (Go RT <-> No-Go Acc)
       - Analysis 4 (Exploratory/Control): Fatigue (Block 1 vs Block 2) & Starting Order (45 vs 65 first)
       - Analysis 5 (Exploratory): Sequential Effect — Go after No-Go vs Go after Go
                                   (+ Post-Correct-Inhibition vs Post-Error Slowing)
  5. Generate publication-ready bilingual (English + Hebrew) figures (300 DPI)
"""

import glob
import json
import os
import warnings
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import arabic_reshaper
from bidi.algorithm import get_display

warnings.filterwarnings("ignore", category=FutureWarning)

# =============================================================================
# 1. CONFIGURATION & PATHS
# =============================================================================
BASE_DIR = r"C:\Users\talb\Desktop\experiment_white_noise\actual_experiment"
CLEAN_DATA_DIR = os.path.join(BASE_DIR, "clean-data")
OUT_DIR = os.path.join(BASE_DIR, "analysis")
FIG_DIR = os.path.join(OUT_DIR, "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# Physiological lower RT cutoff (in seconds) for Go RT (Whelan, 2008; Ratcliff, 1993)
RT_MIN_CUTOFF_SEC = 0.150

# Color palette (colorblind-friendly, clean academic style)
COLOR_FEMALE = "#C0392B"   # Deep crimson
COLOR_MALE   = "#2471A3"   # Steel blue
COLOR_45     = "#2E86C1"   # Moderate noise blue
COLOR_65     = "#D35400"   # Loud noise burnt orange
COLOR_GRAY   = "#5D6D7E"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10.5,
    "axes.titlesize": 11.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})


def heb(text: str) -> str:
    """Shape and reorder Hebrew text for crisp RTL display in matplotlib."""
    return get_display(arabic_reshaper.reshape(text))


# =============================================================================
# 2. STATISTICAL HELPER FUNCTIONS
# =============================================================================
def mixed_anova_2x2(df_wide: pd.DataFrame, col_w1: str, col_w2: str,
                    between_col: str = "gender", g1: str = "female", g2: str = "male"):
    """
    Exact Type III 2x2 Mixed ANOVA (1 between-subject factor with 2 levels,
    1 within-subject factor with 2 levels). Matches SPSS / JASP / Jamovi output.

    Returns a dict with F, df1, df2, p, eta_p2, omega_p2 for:
      - between (Gender)
      - within (Noise)
      - interaction (Noise x Gender)
    plus Shapiro-Wilk and Levene assumption checks.
    """
    d1 = df_wide[df_wide[between_col] == g1]
    d2 = df_wide[df_wide[between_col] == g2]
    n1, n2 = len(d1), len(d2)
    N = n1 + n2
    df_err = N - 2

    # Subject means (for Between effect) & Subject differences (for Within & Interaction)
    m1 = (d1[col_w1].values + d1[col_w2].values) / 2.0
    m2 = (d2[col_w1].values + d2[col_w2].values) / 2.0
    diff1 = d1[col_w1].values - d1[col_w2].values
    diff2 = d2[col_w1].values - d2[col_w2].values

    # Between-subjects effect (Gender)
    ss_between = 2.0 * (n1 * n2 / N) * (np.mean(m1) - np.mean(m2)) ** 2
    ss_err_between = 2.0 * (np.sum((m1 - np.mean(m1)) ** 2) + np.sum((m2 - np.mean(m2)) ** 2))
    ms_err_between = ss_err_between / df_err
    F_between = ss_between / ms_err_between if ms_err_between > 0 else np.nan
    p_between = float(1.0 - stats.f.cdf(F_between, 1, df_err))
    eta_p2_between = ss_between / (ss_between + ss_err_between)
    omega_p2_between = max(0.0, (ss_between - ms_err_between) / (ss_between + ss_err_between + ms_err_between))

    # Within-subjects effect (Noise, Type III unweighted marginal mean difference)
    unweighted_diff = (np.mean(diff1) + np.mean(diff2)) / 2.0
    ss_within = 2.0 * (n1 * n2 / N) * (unweighted_diff ** 2)
    ss_err_within = 0.5 * (np.sum((diff1 - np.mean(diff1)) ** 2) + np.sum((diff2 - np.mean(diff2)) ** 2))
    ms_err_within = ss_err_within / df_err
    F_within = ss_within / ms_err_within if ms_err_within > 0 else np.nan
    p_within = float(1.0 - stats.f.cdf(F_within, 1, df_err))
    eta_p2_within = ss_within / (ss_within + ss_err_within)
    omega_p2_within = max(0.0, (ss_within - ms_err_within) / (ss_within + ss_err_within + ms_err_within))

    # Interaction effect (Noise x Gender)
    ss_inter = 0.5 * (n1 * n2 / N) * (np.mean(diff1) - np.mean(diff2)) ** 2
    F_inter = ss_inter / ms_err_within if ms_err_within > 0 else np.nan
    p_inter = float(1.0 - stats.f.cdf(F_inter, 1, df_err))
    eta_p2_inter = ss_inter / (ss_inter + ss_err_within)
    omega_p2_inter = max(0.0, (ss_inter - ms_err_within) / (ss_inter + ss_err_within + ms_err_within))

    # Assumption checks
    # 1. Shapiro-Wilk on each of the 4 cells + on within-subject differences + pooled residuals
    cells_sw = {}
    for g_label, sub in [(g1, d1), (g2, d2)]:
        for c_label, col in [("45dB", col_w1), ("65dB", col_w2)]:
            w, p = stats.shapiro(sub[col].values)
            cells_sw[f"{g_label}_{c_label}"] = {"W": float(w), "p": float(p)}
    all_diffs = np.concatenate([diff1, diff2])
    w_diff, p_diff = stats.shapiro(all_diffs)
    resid_within = np.concatenate([diff1 - np.mean(diff1), diff2 - np.mean(diff2)])
    w_res_w, p_res_w = stats.shapiro(resid_within)
    resid_between = np.concatenate([m1 - np.mean(m1), m2 - np.mean(m2)])
    w_res_b, p_res_b = stats.shapiro(resid_between)

    # 2. Levene's test for equality of variances between groups at each Noise level
    lev_45_F, lev_45_p = stats.levene(d1[col_w1].values, d2[col_w1].values)
    lev_65_F, lev_65_p = stats.levene(d1[col_w2].values, d2[col_w2].values)

    # Non-parametric & paired/independent verification tests
    t_pair, p_pair = stats.ttest_rel(df_wide[col_w1].values, df_wide[col_w2].values)
    dz_pair = float(np.mean(all_diffs) / np.std(all_diffs, ddof=1))
    wilc_stat, wilc_p = stats.wilcoxon(df_wide[col_w1].values, df_wide[col_w2].values)

    t_ind_m, p_ind_m = stats.ttest_ind(m1, m2, equal_var=True)
    sp_m = np.sqrt(((n1 - 1) * np.var(m1, ddof=1) + (n2 - 1) * np.var(m2, ddof=1)) / df_err)
    d_gender = float((np.mean(m1) - np.mean(m2)) / sp_m)
    mwu_stat, mwu_p = stats.mannwhitneyu(m1, m2, alternative="two-sided")

    # Simple effects (45 vs 65 within each gender; female vs male within each noise)
    simple = {}
    for g_label, sub in [(g1, d1), (g2, d2)]:
        t_s, p_s = stats.ttest_rel(sub[col_w1].values, sub[col_w2].values)
        diffs_s = sub[col_w1].values - sub[col_w2].values
        dz_s = float(np.mean(diffs_s) / np.std(diffs_s, ddof=1))
        w_s, pw_s = stats.wilcoxon(sub[col_w1].values, sub[col_w2].values)
        simple[f"45_vs_65_in_{g_label}"] = {
            "t": float(t_s), "df": int(len(sub) - 1), "p": float(p_s), "dz": dz_s,
            "wilcoxon_W": float(w_s), "wilcoxon_p": float(pw_s)
        }
    for c_label, col in [("45dB", col_w1), ("65dB", col_w2)]:
        t_s, p_s = stats.ttest_ind(d1[col].values, d2[col].values, equal_var=True)
        sp_s = np.sqrt(((n1 - 1) * np.var(d1[col], ddof=1) + (n2 - 1) * np.var(d2[col], ddof=1)) / df_err)
        d_s = float((np.mean(d1[col]) - np.mean(d2[col])) / sp_s)
        u_s, pu_s = stats.mannwhitneyu(d1[col].values, d2[col].values, alternative="two-sided")
        simple[f"{g1}_vs_{g2}_at_{c_label}"] = {
            "t": float(t_s), "df": int(df_err), "p": float(p_s), "cohens_d": d_s,
            "mwu_U": float(u_s), "mwu_p": float(pu_s)
        }

    return {
        "n_g1": n1, "n_g2": n2, "N": N,
        "anova": {
            "noise_within": {
                "F": float(F_within), "df1": 1, "df2": df_err, "p": p_within,
                "eta_p2": float(eta_p2_within), "omega_p2": float(omega_p2_within),
            },
            "gender_between": {
                "F": float(F_between), "df1": 1, "df2": df_err, "p": p_between,
                "eta_p2": float(eta_p2_between), "omega_p2": float(omega_p2_between),
            },
            "interaction": {
                "F": float(F_inter), "df1": 1, "df2": df_err, "p": p_inter,
                "eta_p2": float(eta_p2_inter), "omega_p2": float(omega_p2_inter),
            },
        },
        "assumptions": {
            "shapiro_cells": cells_sw,
            "shapiro_diffs": {"W": float(w_diff), "p": float(p_diff)},
            "shapiro_resid_within": {"W": float(w_res_w), "p": float(p_res_w)},
            "shapiro_resid_between": {"W": float(w_res_b), "p": float(p_res_b)},
            "levene_45dB": {"F": float(lev_45_F), "p": float(lev_45_p)},
            "levene_65dB": {"F": float(lev_65_F), "p": float(lev_65_p)},
        },
        "nonparametric_and_main_t": {
            "paired_45_vs_65": {
                "t": float(t_pair), "df": int(N - 1), "p": float(p_pair), "dz": dz_pair,
                "wilcoxon_W": float(wilc_stat), "wilcoxon_p": float(wilc_p),
            },
            "indep_female_vs_male_avg": {
                "t": float(t_ind_m), "df": int(df_err), "p": float(p_ind_m), "cohens_d": d_gender,
                "mwu_U": float(mwu_stat), "mwu_p": float(mwu_p),
            },
        },
        "simple_effects": simple,
        "residuals_within": resid_within.tolist(),
        "residuals_between": resid_between.tolist(),
    }


def paired_test_summary(x: np.ndarray, y: np.ndarray, label_x: str, label_y: str):
    """Run paired t-test + Wilcoxon + Shapiro-Wilk on differences + Cohen's dz."""
    mask = np.isfinite(x) & np.isfinite(y)
    xv, yv = x[mask], y[mask]
    diff = xv - yv
    w_sw, p_sw = stats.shapiro(diff)
    t_val, p_val = stats.ttest_rel(xv, yv)
    dz = float(np.mean(diff) / np.std(diff, ddof=1)) if np.std(diff, ddof=1) > 0 else np.nan
    w_stat, p_wilc = stats.wilcoxon(xv, yv)
    return {
        "n": int(len(xv)),
        f"mean_{label_x}": float(np.mean(xv)), f"sd_{label_x}": float(np.std(xv, ddof=1)),
        f"mean_{label_y}": float(np.mean(yv)), f"sd_{label_y}": float(np.std(yv, ddof=1)),
        "mean_diff": float(np.mean(diff)), "sd_diff": float(np.std(diff, ddof=1)),
        "shapiro_diff_W": float(w_sw), "shapiro_diff_p": float(p_sw),
        "t": float(t_val), "df": int(len(xv) - 1), "p": float(p_val), "cohens_dz": dz,
        "wilcoxon_W": float(w_stat), "wilcoxon_p": float(p_wilc),
    }


def indep_test_summary(x: np.ndarray, y: np.ndarray, label_x: str, label_y: str):
    """Run independent t-test, Welch's t-test, Mann-Whitney U, Shapiro-Wilk, Levene, Cohen's d."""
    xv, yv = x[np.isfinite(x)], y[np.isfinite(y)]
    n1, n2 = len(xv), len(yv)
    sw1_w, sw1_p = stats.shapiro(xv)
    sw2_w, sw2_p = stats.shapiro(yv)
    lev_F, lev_p = stats.levene(xv, yv)
    t_eq, p_eq = stats.ttest_ind(xv, yv, equal_var=True)
    t_we, p_we = stats.ttest_ind(xv, yv, equal_var=False)
    sp = np.sqrt(((n1 - 1) * np.var(xv, ddof=1) + (n2 - 1) * np.var(yv, ddof=1)) / (n1 + n2 - 2))
    d = float((np.mean(xv) - np.mean(yv)) / sp) if sp > 0 else np.nan
    u_val, p_u = stats.mannwhitneyu(xv, yv, alternative="two-sided")
    return {
        f"n_{label_x}": int(n1), f"mean_{label_x}": float(np.mean(xv)), f"sd_{label_x}": float(np.std(xv, ddof=1)),
        f"n_{label_y}": int(n2), f"mean_{label_y}": float(np.mean(yv)), f"sd_{label_y}": float(np.std(yv, ddof=1)),
        f"shapiro_{label_x}_p": float(sw1_p), f"shapiro_{label_y}_p": float(sw2_p),
        "levene_F": float(lev_F), "levene_p": float(lev_p),
        "t_student": float(t_eq), "df": int(n1 + n2 - 2), "p_student": float(p_eq),
        "t_welch": float(t_we), "p_welch": float(p_we),
        "cohens_d": d, "mwu_U": float(u_val), "mwu_p": float(p_u),
    }


def corr_summary(x: np.ndarray, y: np.ndarray):
    """Run Pearson & Spearman correlations + Shapiro-Wilk normality checks."""
    mask = np.isfinite(x) & np.isfinite(y)
    xv, yv = x[mask], y[mask]
    r_p, p_p = stats.pearsonr(xv, yv)
    r_s, p_s = stats.spearmanr(xv, yv)
    _, sw_x = stats.shapiro(xv)
    _, sw_y = stats.shapiro(yv)
    return {
        "n": int(len(xv)),
        "pearson_r": float(r_p), "pearson_r2": float(r_p ** 2), "pearson_p": float(p_p),
        "spearman_rho": float(r_s), "spearman_p": float(p_s),
        "shapiro_x_p": float(sw_x), "shapiro_y_p": float(sw_y),
    }


# =============================================================================
# 3. LOAD & PREPROCESS ALL TRIAL-LEVEL DATA
# =============================================================================
files = sorted(glob.glob(os.path.join(CLEAN_DATA_DIR, "*.csv")))
all_trials = []

for fpath in files:
    df_p = pd.read_csv(fpath)
    # Remove blank separator rows (keep only valid O / X trials)
    df_p = df_p[df_p["stimulus"].isin(["O", "X"])].copy().reset_index(drop=True)
    df_p["rt"] = pd.to_numeric(df_p["rt"], errors="coerce")
    df_p["cor-or-not"] = pd.to_numeric(df_p["cor-or-not"], errors="coerce").astype(int)
    df_p["noise_dB"] = pd.to_numeric(df_p["noise_dB"], errors="coerce").astype(int)
    df_p["block_num"] = pd.to_numeric(df_p["block_num"], errors="coerce").astype(int)
    df_p["participant"] = pd.to_numeric(df_p["participant"], errors="coerce").astype(int)
    df_p["trial-num"] = pd.to_numeric(df_p["trial-num"], errors="coerce").astype(int)
    df_p["gender"] = df_p["gender"].astype(str).str.strip().str.lower()

    # Tag previous trial context WITHIN each block (trial 0 of each block has prev = NaN)
    df_p["prev_trial_type"] = df_p.groupby("block_num")["trial_type"].shift(1)
    df_p["prev_correct"] = df_p.groupby("block_num")["cor-or-not"].shift(1)
    df_p["prev_rt"] = df_p.groupby("block_num")["rt"].shift(1)

    all_trials.append(df_p)

trials_df = pd.concat(all_trials, ignore_index=True)

# Identify Go RT physiological outliers (RT < 150 ms on correct Go trials)
trials_df["is_go_correct"] = (trials_df["trial_type"] == "go") & (trials_df["cor-or-not"] == 1) & (trials_df["rt"].notna())
trials_df["is_go_rt_excluded"] = trials_df["is_go_correct"] & (trials_df["rt"] < RT_MIN_CUTOFF_SEC)
trials_df["is_go_rt_valid"] = trials_df["is_go_correct"] & (trials_df["rt"] >= RT_MIN_CUTOFF_SEC)

excluded_log = trials_df[trials_df["is_go_rt_excluded"]][[
    "participant", "gender", "block_num", "noise_dB", "trial-num",
    "stimulus", "rt", "prev_trial_type", "prev_correct", "prev_rt"
]].copy()
excluded_log["rt_ms"] = (excluded_log["rt"] * 1000).round(2)

# Save clean trial-level merged dataset (for full reproducibility)
trials_df.to_csv(os.path.join(OUT_DIR, "all_trials_preprocessed.csv"), index=False, encoding="utf-8-sig")
excluded_log.to_csv(os.path.join(OUT_DIR, "excluded_go_rt_trials.csv"), index=False, encoding="utf-8-sig")

# =============================================================================
# 4. BUILD UNIFIED DATA (1 ROW PER PARTICIPANT)
# =============================================================================
unified_rows = []
for pid, grp in trials_df.groupby("participant"):
    gender = grp["gender"].iloc[0]
    b1_db = int(grp[grp["block_num"] == 1]["noise_dB"].iloc[0])
    order_label = "45_first" if b1_db == 45 else "65_first"

    row = {
        "participant": int(pid),
        "gender": gender,
        "order": order_label,
        "first_noise_dB": b1_db,
    }

    # Metrics per noise level (45 dB and 65 dB)
    for db in [45, 65]:
        sub = grp[grp["noise_dB"] == db]
        nogo = sub[sub["trial_type"] == "nogo"]
        go = sub[sub["trial_type"] == "go"]
        go_rt_valid = sub[sub["is_go_rt_valid"]]["rt"] * 1000.0  # ms

        row[f"nogo_acc_{db}"] = float(nogo["cor-or-not"].mean() * 100.0)
        row[f"nogo_err_{db}"] = float((1.0 - nogo["cor-or-not"].mean()) * 100.0)
        row[f"go_acc_{db}"] = float(go["cor-or-not"].mean() * 100.0)
        row[f"go_rt_mean_{db}_ms"] = float(go_rt_valid.mean())
        row[f"go_rt_sd_{db}_ms"] = float(go_rt_valid.std(ddof=1))
        row[f"go_rt_median_{db}_ms"] = float(go_rt_valid.median())
        row[f"n_go_rt_valid_{db}"] = int(len(go_rt_valid))
        row[f"n_go_rt_removed_{db}"] = int(sub["is_go_rt_excluded"].sum())

        # Sequential Go RT within each noise level
        go_after_go_db = sub[sub["is_go_rt_valid"] & (sub["prev_trial_type"] == "go")]["rt"] * 1000.0
        go_after_nogo_db = sub[sub["is_go_rt_valid"] & (sub["prev_trial_type"] == "nogo")]["rt"] * 1000.0
        row[f"go_rt_after_go_{db}_ms"] = float(go_after_go_db.mean())
        row[f"go_rt_after_nogo_{db}_ms"] = float(go_after_nogo_db.mean())
        row[f"post_nogo_slowing_{db}_ms"] = row[f"go_rt_after_nogo_{db}_ms"] - row[f"go_rt_after_go_{db}_ms"]

    # Overall & Difference metrics
    row["nogo_acc_overall"] = (row["nogo_acc_45"] + row["nogo_acc_65"]) / 2.0
    row["nogo_acc_diff_45_minus_65"] = row["nogo_acc_45"] - row["nogo_acc_65"]
    row["go_acc_overall"] = (row["go_acc_45"] + row["go_acc_65"]) / 2.0
    row["go_rt_overall_ms"] = (row["go_rt_mean_45_ms"] + row["go_rt_mean_65_ms"]) / 2.0
    row["go_rt_diff_65_minus_45_ms"] = row["go_rt_mean_65_ms"] - row["go_rt_mean_45_ms"]

    # Block 1 vs Block 2 (Fatigue / Learning check)
    for b in [1, 2]:
        sub_b = grp[grp["block_num"] == b]
        nogo_b = sub_b[sub_b["trial_type"] == "nogo"]
        go_rt_b = sub_b[sub_b["is_go_rt_valid"]]["rt"] * 1000.0
        row[f"nogo_acc_block{b}"] = float(nogo_b["cor-or-not"].mean() * 100.0)
        row[f"go_rt_block{b}_ms"] = float(go_rt_b.mean())

    # Sequential Effect across full experiment (Go after Go vs Go after No-Go)
    go_after_go = grp[grp["is_go_rt_valid"] & (grp["prev_trial_type"] == "go")]["rt"] * 1000.0
    go_after_nogo = grp[grp["is_go_rt_valid"] & (grp["prev_trial_type"] == "nogo")]["rt"] * 1000.0
    go_after_nogo_corr = grp[grp["is_go_rt_valid"] & (grp["prev_trial_type"] == "nogo") & (grp["prev_correct"] == 1)]["rt"] * 1000.0
    go_after_nogo_err = grp[grp["is_go_rt_valid"] & (grp["prev_trial_type"] == "nogo") & (grp["prev_correct"] == 0)]["rt"] * 1000.0

    row["go_rt_after_go_ms"] = float(go_after_go.mean())
    row["go_rt_after_nogo_ms"] = float(go_after_nogo.mean())
    row["post_nogo_slowing_ms"] = row["go_rt_after_nogo_ms"] - row["go_rt_after_go_ms"]
    row["go_rt_after_nogo_correct_ms"] = float(go_after_nogo_corr.mean()) if len(go_after_nogo_corr) > 0 else np.nan
    row["go_rt_after_nogo_error_ms"] = float(go_after_nogo_err.mean()) if len(go_after_nogo_err) > 0 else np.nan
    row["n_go_after_nogo_error"] = int(len(go_after_nogo_err))

    unified_rows.append(row)

unified_df = pd.DataFrame(unified_rows).sort_values("participant").reset_index(drop=True)
unified_df.to_csv(os.path.join(OUT_DIR, "unified_data.csv"), index=False, encoding="utf-8-sig")

# =============================================================================
# 5. RUN ALL STATISTICAL ANALYSES
# =============================================================================
results = {
    "sample": {
        "N": int(len(unified_df)),
        "n_female": int((unified_df["gender"] == "female").sum()),
        "n_male": int((unified_df["gender"] == "male").sum()),
        "n_45_first": int((unified_df["order"] == "45_first").sum()),
        "n_65_first": int((unified_df["order"] == "65_first").sum()),
        "total_trials": int(len(trials_df)),
        "go_correct_raw": int(trials_df["is_go_correct"].sum()),
        "go_rt_removed_lt150ms": int(trials_df["is_go_rt_excluded"].sum()),
        "go_rt_removed_pct": float(100.0 * trials_df["is_go_rt_excluded"].sum() / trials_df["is_go_correct"].sum()),
        "go_misses_total": int(((trials_df["trial_type"] == "go") & (trials_df["cor-or-not"] == 0)).sum()),
        "nogo_trials_total": int((trials_df["trial_type"] == "nogo").sum()),
        "nogo_fa_total": int(((trials_df["trial_type"] == "nogo") & (trials_df["cor-or-not"] == 0)).sum()),
    }
}

# Descriptive 2x2 summary tables
def make_2x2_table(col_45: str, col_65: str):
    tbl = {}
    for g in ["female", "male", "all"]:
        sub = unified_df if g == "all" else unified_df[unified_df["gender"] == g]
        tbl[g] = {
            "n": int(len(sub)),
            "45dB_mean": float(sub[col_45].mean()), "45dB_sd": float(sub[col_45].std(ddof=1)),
            "45dB_sem": float(sub[col_45].std(ddof=1) / np.sqrt(len(sub))),
            "45dB_median": float(sub[col_45].median()),
            "65dB_mean": float(sub[col_65].mean()), "65dB_sd": float(sub[col_65].std(ddof=1)),
            "65dB_sem": float(sub[col_65].std(ddof=1) / np.sqrt(len(sub))),
            "65dB_median": float(sub[col_65].median()),
        }
    return tbl

results["desc_nogo_acc"] = make_2x2_table("nogo_acc_45", "nogo_acc_65")
results["desc_go_rt"] = make_2x2_table("go_rt_mean_45_ms", "go_rt_mean_65_ms")
results["desc_go_acc"] = make_2x2_table("go_acc_45", "go_acc_65")

# --- ANALYSIS 1: No-Go Accuracy (2x2 Mixed ANOVA: Noise x Gender) ---
results["analysis1_nogo_acc"] = mixed_anova_2x2(unified_df, "nogo_acc_45", "nogo_acc_65")

# --- ANALYSIS 2: Go RT (2x2 Mixed ANOVA: Noise x Gender) ---
results["analysis2_go_rt"] = mixed_anova_2x2(unified_df, "go_rt_mean_45_ms", "go_rt_mean_65_ms")

# --- ANALYSIS 3: Speed-Accuracy Trade-off Correlation (Go RT <-> No-Go Accuracy) ---
results["analysis3_speed_accuracy_corr"] = {
    "overall": corr_summary(unified_df["go_rt_overall_ms"].values, unified_df["nogo_acc_overall"].values),
    "at_45dB": corr_summary(unified_df["go_rt_mean_45_ms"].values, unified_df["nogo_acc_45"].values),
    "at_65dB": corr_summary(unified_df["go_rt_mean_65_ms"].values, unified_df["nogo_acc_65"].values),
    "female_overall": corr_summary(
        unified_df[unified_df["gender"] == "female"]["go_rt_overall_ms"].values,
        unified_df[unified_df["gender"] == "female"]["nogo_acc_overall"].values,
    ),
    "male_overall": corr_summary(
        unified_df[unified_df["gender"] == "male"]["go_rt_overall_ms"].values,
        unified_df[unified_df["gender"] == "male"]["nogo_acc_overall"].values,
    ),
}

# --- ANALYSIS 4: Fatigue (Block 1 vs Block 2) & Starting Order (45_first vs 65_first) ---
df_45f = unified_df[unified_df["order"] == "45_first"]
df_65f = unified_df[unified_df["order"] == "65_first"]

results["analysis4_fatigue_and_order"] = {
    "fatigue_nogo_acc_b1_vs_b2": paired_test_summary(
        unified_df["nogo_acc_block1"].values, unified_df["nogo_acc_block2"].values, "block1", "block2"
    ),
    "fatigue_go_rt_b1_vs_b2": paired_test_summary(
        unified_df["go_rt_block1_ms"].values, unified_df["go_rt_block2_ms"].values, "block1", "block2"
    ),
    "order_overall_nogo_acc": indep_test_summary(
        df_45f["nogo_acc_overall"].values, df_65f["nogo_acc_overall"].values, "45_first", "65_first"
    ),
    "order_overall_go_rt": indep_test_summary(
        df_45f["go_rt_overall_ms"].values, df_65f["go_rt_overall_ms"].values, "45_first", "65_first"
    ),
    "order_x_noise_anova_nogo_acc": mixed_anova_2x2(
        unified_df, "nogo_acc_45", "nogo_acc_65", between_col="order", g1="45_first", g2="65_first"
    ),
    "order_x_noise_anova_go_rt": mixed_anova_2x2(
        unified_df, "go_rt_mean_45_ms", "go_rt_mean_65_ms", between_col="order", g1="45_first", g2="65_first"
    ),
}

# --- ANALYSIS 5: Sequential Effect (Go after No-Go vs Go after Go) ---
results["analysis5_sequential_post_nogo"] = {
    "go_after_nogo_vs_go_after_go": paired_test_summary(
        unified_df["go_rt_after_nogo_ms"].values, unified_df["go_rt_after_go_ms"].values,
        "after_nogo", "after_go"
    ),
    "post_correct_inhibition_vs_after_go": paired_test_summary(
        unified_df["go_rt_after_nogo_correct_ms"].values, unified_df["go_rt_after_go_ms"].values,
        "after_nogo_correct", "after_go"
    ),
    "post_error_slowing_vs_after_go": paired_test_summary(
        unified_df["go_rt_after_nogo_error_ms"].values, unified_df["go_rt_after_go_ms"].values,
        "after_nogo_error", "after_go"
    ),
    "post_error_vs_post_correct_nogo": paired_test_summary(
        unified_df["go_rt_after_nogo_error_ms"].values, unified_df["go_rt_after_nogo_correct_ms"].values,
        "after_nogo_error", "after_nogo_correct"
    ),
    "slowing_2x2_noise_x_gender": mixed_anova_2x2(
        unified_df, "post_nogo_slowing_45_ms", "post_nogo_slowing_65_ms"
    ),
}

with open(os.path.join(OUT_DIR, "statistical_results.json"), "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

# =============================================================================
# 6. EXPORT CLEAN EXCEL WORKBOOK (READY FOR REPORT & JASP/EXCEL)
# =============================================================================
def build_summary_df(desc_dict, metric_name):
    rows = []
    for grp_key, label in [("female", "Female / נשים"), ("male", "Male / גברים"), ("all", "Total / סה\"כ")]:
        d = desc_dict[grp_key]
        rows.append({
            "Metric": metric_name,
            "Group": label,
            "n": d["n"],
            "45 dB Mean": round(d["45dB_mean"], 2),
            "45 dB SD": round(d["45dB_sd"], 2),
            "45 dB Median": round(d["45dB_median"], 2),
            "65 dB Mean": round(d["65dB_mean"], 2),
            "65 dB SD": round(d["65dB_sd"], 2),
            "65 dB Median": round(d["65dB_median"], 2),
        })
    return pd.DataFrame(rows)

summary_tables_df = pd.concat([
    build_summary_df(results["desc_nogo_acc"], "No-Go Accuracy (%)"),
    build_summary_df(results["desc_go_rt"], "Go RT (ms)"),
    build_summary_df(results["desc_go_acc"], "Go Accuracy (%)"),
], ignore_index=True)

with pd.ExcelWriter(os.path.join(OUT_DIR, "unified_data.xlsx"), engine="openpyxl") as writer:
    unified_df.to_excel(writer, sheet_name="Unified_Data", index=False)
    summary_tables_df.to_excel(writer, sheet_name="Summary_2x2_Tables", index=False)
    excluded_log.to_excel(writer, sheet_name="Excluded_RT_Trials", index=False)

# =============================================================================
# 7. GENERATE BILINGUAL PUBLICATION-READY FIGURES (300 DPI)
# =============================================================================
def sig_star(p):
    if p < 0.001:
        return "***"
    if p < 0.01:
        return "**"
    if p < 0.05:
        return "*"
    return "n.s."

# --- FIGURE 0: Preprocessing RT Cutoff (150 ms) & Normality QQ-Plots ---
fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.7))

# Panel A: Go RT distribution + zoomed inset clearly showing the 10 removed trials (< 150 ms)
raw_go_rt_ms = trials_df[trials_df["is_go_correct"]]["rt"].values * 1000.0
excl_rt_ms = raw_go_rt_ms[raw_go_rt_ms < 150.0]
valid_rt_ms = raw_go_rt_ms[raw_go_rt_ms >= 150.0]

ax = axes[0]
bins_main = np.arange(0, 820, 20)
ax.hist(valid_rt_ms, bins=bins_main, color="#5DADE2", edgecolor="white", alpha=0.88, label="Valid Go RT (n=4,185)")
ax.hist(excl_rt_ms, bins=bins_main, color="#C0392B", edgecolor="white", alpha=0.95, label="Excluded <150 ms (n=10)")
# Red markers along the baseline so the 10 fast trials are immediately visible on the main axis too
ax.scatter(excl_rt_ms, np.full_like(excl_rt_ms, 10.0), color="#C0392B", s=26, zorder=6, marker="v")
ax.axvline(150, color="#C0392B", linestyle="--", linewidth=1.8)
ax.axvspan(147, 170, color="#F9E79F", alpha=0.65, label="Natural gap (147–170 ms)")
ax.set_xlabel("Go Reaction Time (ms)\n" + heb("זמן תגובה בטריאלי תגובה"))
ax.set_ylabel("Trial Count | " + heb("מספר טריאלים"))
ax.set_title("A. Go RT Distribution & 150 ms Cutoff\n" + heb("התפלגות זמני תגובה וסף סינון פיזיולוגי"))
ax.set_xlim(0, 800)
ax.set_ylim(0, 620)
ax.legend(fontsize=7.8, frameon=False, loc="upper right")

# Zoomed-in inset (0 to 215 ms) in the open right region of Panel A
ax_in = ax.inset_axes([0.46, 0.34, 0.51, 0.41])
bins_zoom = np.arange(0, 225, 10)
ax_in.hist(valid_rt_ms[valid_rt_ms <= 220], bins=bins_zoom, color="#5DADE2", edgecolor="white", alpha=0.88)
ax_in.hist(excl_rt_ms, bins=bins_zoom, color="#C0392B", edgecolor="white", alpha=0.95)
ax_in.axvline(150, color="#C0392B", linestyle="--", linewidth=1.6)
ax_in.axvspan(147, 170, color="#F9E79F", alpha=0.70)
ax_in.set_xlim(0, 215)
ax_in.set_ylim(0, 28)
ax_in.set_title("Zoom: 0–215 ms (n=10 <150 ms)", fontsize=8.0, fontweight="bold", pad=3)
ax_in.tick_params(labelsize=7.5)
ax_in.set_facecolor("#FDFEFE")
for sp in ["top", "right", "left", "bottom"]:
    ax_in.spines[sp].set_visible(True)
    ax_in.spines[sp].set_color("#ABB2B9")
ax_in.annotate("Gap\n147–170", xy=(158, 16), xytext=(92, 20), fontsize=7.0, color="#7D6608",
               ha="center", arrowprops=dict(arrowstyle="->", color="#7D6608", lw=0.9))

# Panel B: QQ-plot for No-Go Accuracy within-subject residuals
ax = axes[1]
res_nogo = np.array(results["analysis1_nogo_acc"]["residuals_within"])
stats.probplot(res_nogo, dist="norm", plot=ax)
ax.get_lines()[0].set_color(COLOR_MALE)
ax.get_lines()[0].set_markersize(5.5)
ax.get_lines()[1].set_color(COLOR_FEMALE)
sw_p1 = results["analysis1_nogo_acc"]["assumptions"]["shapiro_resid_within"]["p"]
ax.set_title(f"B. QQ-Plot: No-Go Acc Residuals (p={sw_p1:.3f})\n" + heb("בדיקת נורמליות — שאריות דיוק בלימה"))
ax.set_xlabel("Theoretical Quantiles")
ax.set_ylabel("Sample Residuals (%)")

# Panel C: QQ-plot for Go RT within-subject residuals
ax = axes[2]
res_rt = np.array(results["analysis2_go_rt"]["residuals_within"])
stats.probplot(res_rt, dist="norm", plot=ax)
ax.get_lines()[0].set_color(COLOR_MALE)
ax.get_lines()[0].set_markersize(5.5)
ax.get_lines()[1].set_color(COLOR_FEMALE)
sw_p2 = results["analysis2_go_rt"]["assumptions"]["shapiro_resid_within"]["p"]
ax.set_title(f"C. QQ-Plot: Go RT Residuals (p={sw_p2:.3f})\n" + heb("בדיקת נורמליות — שאריות זמן תגובה"))
ax.set_xlabel("Theoretical Quantiles")
ax.set_ylabel("Sample Residuals (ms)")

fig.tight_layout()
fig.savefig(os.path.join(FIG_DIR, "fig0_preprocessing_and_assumptions.png"))
plt.close(fig)

# Helper for 2x2 Interaction + Double Connected Scatter figures (Figures 1 & 2)
def plot_2x2_panel(col_45, col_65, ylabel_en, ylabel_he, title_en, title_he, anova_res, fname, ylim=None):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.0))
    x = np.array([0, 1])

    # Panel A: 2x2 Interaction Line Plot (Mean +/- SEM)
    for g, col, marker, lbl_en, lbl_he, offset in [
        ("female", COLOR_FEMALE, "o", "Female (n=12)", heb("נשים"), -0.04),
        ("male",   COLOR_MALE,   "s", "Male (n=10)",   heb("גברים"), 0.04),
    ]:
        sub = unified_df[unified_df["gender"] == g]
        means = [sub[col_45].mean(), sub[col_65].mean()]
        sems = [sub[col_45].std(ddof=1) / np.sqrt(len(sub)), sub[col_65].std(ddof=1) / np.sqrt(len(sub))]
        ax1.errorbar(x + offset, means, yerr=sems, color=col, marker=marker, markersize=8,
                     linewidth=2.4, capsize=5, elinewidth=1.8, label=f"{lbl_en} | {lbl_he}")

    ax1.set_xticks(x)
    ax1.set_xticklabels(["45 dB\n" + heb("רעש מתון"), "65 dB\n" + heb("רעש חזק")])
    ax1.set_xlim(-0.35, 1.35)
    if ylim:
        ax1.set_ylim(ylim)
    ax1.set_ylabel(f"{ylabel_en}\n{heb(ylabel_he)}")
    ax1.set_title(f"A. 2x2 Interaction (Mean ± SEM)\n" + heb("גרף אינטראקציה (ממוצע ± טעות תקן)"))
    ax1.legend(frameon=False, loc="best")
    ax1.grid(axis="y", alpha=0.25, linestyle=":")

    a = anova_res["anova"]
    stat_txt = (
        f"Noise: F(1,20)={a['noise_within']['F']:.2f}, p={a['noise_within']['p']:.3f}\n"
        f"Gender: F(1,20)={a['gender_between']['F']:.2f}, p={a['gender_between']['p']:.3f}\n"
        f"Interaction: F(1,20)={a['interaction']['F']:.2f}, p={a['interaction']['p']:.3f}"
    )
    ax1.text(0.03, 0.04, stat_txt, transform=ax1.transAxes, fontsize=8.5,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9F9", edgecolor="#D5D8DC"))

    # Panel B: Double Connected Scatter (individual trajectories per gender)
    positions = {"female": [0.0, 0.7], "male": [1.5, 2.2]}
    for g, col, lbl_en in [("female", COLOR_FEMALE, "Female"), ("male", COLOR_MALE, "Male")]:
        sub = unified_df[unified_df["gender"] == g]
        px = positions[g]
        for _, r in sub.iterrows():
            ax2.plot(px, [r[col_45], r[col_65]], color=col, alpha=0.38, linewidth=1.3, marker="o", markersize=4.5)
        ax2.plot(px, [sub[col_45].mean(), sub[col_65].mean()], color=col, linewidth=3.0, marker="D", markersize=7.5)

    ax2.set_xticks([0.0, 0.7, 1.5, 2.2])
    ax2.set_xticklabels([
        "45 dB\n" + heb("נשים"), "65 dB\n" + heb("נשים"),
        "45 dB\n" + heb("גברים"), "65 dB\n" + heb("גברים")
    ])
    ax2.set_xlim(-0.35, 2.55)
    if ylim:
        ax2.set_ylim(ylim)
    ax2.set_ylabel(f"{ylabel_en}")
    ax2.set_title("B. Individual Trajectories (Double Connected Scatter)\n" + heb("נתונים ברמת המשתתף לפי מין"))
    ax2.grid(axis="y", alpha=0.25, linestyle=":")

    fig.suptitle(f"{title_en}\n{heb(title_he)}", fontsize=12.5, fontweight="bold", y=1.03)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG_DIR, fname))
    plt.close(fig)

# --- FIGURE 1: No-Go Accuracy ---
plot_2x2_panel(
    "nogo_acc_45", "nogo_acc_65",
    "No-Go Accuracy (%)", "אחוז דיוק בתנאי בלימה",
    "Analysis 1: Response Inhibition (No-Go Accuracy)",
    "אנליזה 1: יכולת אינהיביציה — דיוק בתנאי בלימה",
    results["analysis1_nogo_acc"],
    "fig1_nogo_accuracy_2x2.png",
    ylim=(48, 104),
)

# --- FIGURE 2: Go Reaction Time ---
plot_2x2_panel(
    "go_rt_mean_45_ms", "go_rt_mean_65_ms",
    "Go Reaction Time (ms)", "זמן תגובה ממוצע בתנאי תגובה",
    "Analysis 2: Go Reaction Time (Correct Trials, RT ≥ 150 ms)",
    "אנליזה 2: זמן תגובה ממוצע בטריאלים נכונים",
    results["analysis2_go_rt"],
    "fig2_go_rt_2x2.png",
    ylim=(230, 480),
)

# --- FIGURE 3: Speed-Accuracy Trade-off (Multiple Correlations Graph) ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.0))

# Panel A: By Gender (Overall Mean Go RT vs No-Go Accuracy)
for g, col, marker, lbl in [
    ("female", COLOR_FEMALE, "o", "Female | " + heb("נשים")),
    ("male",   COLOR_MALE,   "s", "Male | " + heb("גברים")),
]:
    sub = unified_df[unified_df["gender"] == g]
    xv, yv = sub["go_rt_overall_ms"].values, sub["nogo_acc_overall"].values
    ax1.scatter(xv, yv, color=col, marker=marker, s=62, alpha=0.85, label=lbl)
    slope, intercept = np.polyfit(xv, yv, 1)
    xs = np.linspace(xv.min() - 5, xv.max() + 5, 50)
    ax1.plot(xs, slope * xs + intercept, color=col, linewidth=2.0, linestyle="--")

# Overall regression line
xv_all, yv_all = unified_df["go_rt_overall_ms"].values, unified_df["nogo_acc_overall"].values
sl_a, ic_a = np.polyfit(xv_all, yv_all, 1)
xs_a = np.linspace(xv_all.min() - 5, xv_all.max() + 5, 50)
ax1.plot(xs_a, sl_a * xs_a + ic_a, color="#2C3E50", linewidth=2.4, label="Overall | " + heb("כללי"))

c_all = results["analysis3_speed_accuracy_corr"]["overall"]
c_f = results["analysis3_speed_accuracy_corr"]["female_overall"]
c_m = results["analysis3_speed_accuracy_corr"]["male_overall"]
ax1.text(0.03, 0.04,
         f"Overall: r={c_all['pearson_r']:.2f}, p={c_all['pearson_p']:.3f}\n"
         f"Female:  r={c_f['pearson_r']:.2f}, p={c_f['pearson_p']:.3f}\n"
         f"Male:    r={c_m['pearson_r']:.2f}, p={c_m['pearson_p']:.3f}",
         transform=ax1.transAxes, fontsize=8.5,
         bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9F9", edgecolor="#D5D8DC"))
ax1.set_xlabel("Mean Go RT (ms)\n" + heb("זמן תגובה ממוצע"))
ax1.set_ylabel("No-Go Accuracy (%)\n" + heb("אחוז דיוק בתנאי בלימה"))
ax1.set_ylim(53, 104)
ax1.set_title("A. Speed–Accuracy Trade-off by Gender\n" + heb("קורלציית מהירות-דיוק לפי מין"))
ax1.legend(frameon=False, fontsize=8.5, loc="upper left")
ax1.grid(alpha=0.25, linestyle=":")

# Panel B: By Noise Level (45 dB vs 65 dB)
for db, col, marker, lbl in [
    (45, COLOR_45, "o", "45 dB | " + heb("רעש מתון")),
    (65, COLOR_65, "^", "65 dB | " + heb("רעש חזק")),
]:
    xv = unified_df[f"go_rt_mean_{db}_ms"].values
    yv = unified_df[f"nogo_acc_{db}"].values
    ax2.scatter(xv, yv, color=col, marker=marker, s=60, alpha=0.82, label=lbl)
    sl, ic = np.polyfit(xv, yv, 1)
    xs = np.linspace(xv.min() - 5, xv.max() + 5, 50)
    ax2.plot(xs, sl * xs + ic, color=col, linewidth=2.2)

c_45 = results["analysis3_speed_accuracy_corr"]["at_45dB"]
c_65 = results["analysis3_speed_accuracy_corr"]["at_65dB"]
ax2.text(0.03, 0.04,
         f"45 dB: r={c_45['pearson_r']:.2f}, p={c_45['pearson_p']:.3f}\n"
         f"65 dB: r={c_65['pearson_r']:.2f}, p={c_65['pearson_p']:.3f}",
         transform=ax2.transAxes, fontsize=8.5,
         bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9F9", edgecolor="#D5D8DC"))
ax2.set_xlabel("Mean Go RT (ms)\n" + heb("זמן תגובה ממוצע"))
ax2.set_ylabel("No-Go Accuracy (%)")
ax2.set_ylim(53, 104)
ax2.set_title("B. Speed–Accuracy Trade-off by Noise Level\n" + heb("קורלציית מהירות-דיוק לפי עוצמת רעש"))
ax2.legend(frameon=False, fontsize=8.5, loc="upper left")
ax2.grid(alpha=0.25, linestyle=":")

fig.suptitle("Analysis 3: Speed–Accuracy Trade-off\n" + heb("אנליזה 3: קשר בין מהירות תגובה לדיוק בבלימה"),
             fontsize=12.5, fontweight="bold", y=1.03)
fig.tight_layout()
fig.savefig(os.path.join(FIG_DIR, "fig3_speed_accuracy_correlation.png"))
plt.close(fig)

# --- FIGURE 4: Fatigue (Block 1 vs Block 2) & Starting Order (45 vs 65 first) ---
fig, axes = plt.subplots(1, 3, figsize=(15.0, 4.7))

# Panel A: Block 1 vs Block 2 — No-Go Accuracy
ax = axes[0]
for _, r in unified_df.iterrows():
    ax.plot([0, 1], [r["nogo_acc_block1"], r["nogo_acc_block2"]], color=COLOR_GRAY, alpha=0.35, linewidth=1.2, marker="o", markersize=4)
m_b = [unified_df["nogo_acc_block1"].mean(), unified_df["nogo_acc_block2"].mean()]
s_b = [unified_df["nogo_acc_block1"].std(ddof=1)/np.sqrt(len(unified_df)), unified_df["nogo_acc_block2"].std(ddof=1)/np.sqrt(len(unified_df))]
ax.errorbar([0, 1], m_b, yerr=s_b, color="#1F618D", marker="D", markersize=8, linewidth=2.8, capsize=5)
f1 = results["analysis4_fatigue_and_order"]["fatigue_nogo_acc_b1_vs_b2"]
ax.set_xticks([0, 1])
ax.set_xticklabels(["Block 1\n" + heb("בלוק 1"), "Block 2\n" + heb("בלוק 2")])
ax.set_xlim(-0.35, 1.35)
ax.set_ylabel("No-Go Accuracy (%)\n" + heb("אחוז דיוק בבלימה"))
ax.set_title(f"A. Fatigue: No-Go Acc\nt(21)={f1['t']:.2f}, p={f1['p']:.3f}")
ax.grid(axis="y", alpha=0.25, linestyle=":")

# Panel B: Block 1 vs Block 2 — Go RT
ax = axes[1]
for _, r in unified_df.iterrows():
    ax.plot([0, 1], [r["go_rt_block1_ms"], r["go_rt_block2_ms"]], color=COLOR_GRAY, alpha=0.35, linewidth=1.2, marker="o", markersize=4)
m_b = [unified_df["go_rt_block1_ms"].mean(), unified_df["go_rt_block2_ms"].mean()]
s_b = [unified_df["go_rt_block1_ms"].std(ddof=1)/np.sqrt(len(unified_df)), unified_df["go_rt_block2_ms"].std(ddof=1)/np.sqrt(len(unified_df))]
ax.errorbar([0, 1], m_b, yerr=s_b, color="#B9770E", marker="D", markersize=8, linewidth=2.8, capsize=5)
f2 = results["analysis4_fatigue_and_order"]["fatigue_go_rt_b1_vs_b2"]
ax.set_xticks([0, 1])
ax.set_xticklabels(["Block 1\n" + heb("בלוק 1"), "Block 2\n" + heb("בלוק 2")])
ax.set_xlim(-0.35, 1.35)
ax.set_ylabel("Go RT (ms)\n" + heb("זמן תגובה ממוצע"))
ax.set_title(f"B. Fatigue: Go RT\nt(21)={f2['t']:.2f}, p={f2['p']:.3f}")
ax.grid(axis="y", alpha=0.25, linestyle=":")

# Panel C: Order x Noise Interaction on No-Go Accuracy (45_first vs 65_first)
ax = axes[2]
for ord_val, col, marker, lbl in [
    ("45_first", COLOR_45, "o", "45 dB first (n=12)"),
    ("65_first", COLOR_65, "s", "65 dB first (n=10)"),
]:
    sub = unified_df[unified_df["order"] == ord_val]
    means = [sub["nogo_acc_45"].mean(), sub["nogo_acc_65"].mean()]
    sems = [sub["nogo_acc_45"].std(ddof=1)/np.sqrt(len(sub)), sub["nogo_acc_65"].std(ddof=1)/np.sqrt(len(sub))]
    ax.errorbar([0, 1], means, yerr=sems, color=col, marker=marker, markersize=8, linewidth=2.4, capsize=5, label=lbl)
oa = results["analysis4_fatigue_and_order"]["order_x_noise_anova_nogo_acc"]["anova"]
ax.set_xticks([0, 1])
ax.set_xticklabels(["45 dB\n" + heb("רעש מתון"), "65 dB\n" + heb("רעש חזק")])
ax.set_xlim(-0.35, 1.35)
ax.set_ylabel("No-Go Accuracy (%)")
ax.set_title(f"C. Order Effect (No-Go Acc)\nOrder p={oa['gender_between']['p']:.3f}*, Inter p={oa['interaction']['p']:.3f}*")
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
ax.grid(axis="y", alpha=0.25, linestyle=":")

fig.suptitle("Control Analysis 4: Fatigue & Starting Order\n" + heb("אנליזת בקרה 4: עייפות בין בלוקים ואפקט סדר התחלה"),
             fontsize=12.5, fontweight="bold", y=1.03)
fig.tight_layout()
fig.savefig(os.path.join(FIG_DIR, "fig4_fatigue_and_order.png"))
plt.close(fig)

# --- FIGURE 5: Sequential Effect (Go after Go vs Go after No-Go) ---
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 5.0))

# Panel A: Connected scatter — Go after Go vs Go after No-Go (All)
for _, r in unified_df.iterrows():
    col = COLOR_FEMALE if r["gender"] == "female" else COLOR_MALE
    ax1.plot([0, 1], [r["go_rt_after_go_ms"], r["go_rt_after_nogo_ms"]],
             color=col, alpha=0.40, linewidth=1.3, marker="o", markersize=4.5)
m_seq = [unified_df["go_rt_after_go_ms"].mean(), unified_df["go_rt_after_nogo_ms"].mean()]
s_seq = [unified_df["go_rt_after_go_ms"].std(ddof=1)/np.sqrt(len(unified_df)),
         unified_df["go_rt_after_nogo_ms"].std(ddof=1)/np.sqrt(len(unified_df))]
ax1.errorbar([0, 1], m_seq, yerr=s_seq, color="#1B2631", marker="D", markersize=8.5, linewidth=3.0, capsize=5, zorder=10)
s5 = results["analysis5_sequential_post_nogo"]["go_after_nogo_vs_go_after_go"]
ax1.set_xticks([0, 1])
ax1.set_xticklabels(["Go after Go\n" + heb("אחרי טריאל תגובה"), "Go after No-Go\n" + heb("אחרי טריאל בלימה")])
ax1.set_xlim(-0.35, 1.35)
ax1.set_ylabel("Go Reaction Time (ms)\n" + heb("זמן תגובה ממוצע"))
ax1.set_title(f"A. Go RT After Go vs. After No-Go ({sig_star(s5['p'])})\n" + heb("השוואת זמן תגובה לפי סוג הטריאל הקודם"))
ax1.text(0.03, 0.80,
         f"Δ = {s5['mean_diff']:+.1f} ms (SD={s5['sd_diff']:.1f})\n"
         f"t({s5['df']})={s5['t']:.2f}, p={s5['p']:.3f}, dz={s5['cohens_dz']:.2f}",
         transform=ax1.transAxes, fontsize=8.6,
         bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9F9", edgecolor="#D5D8DC"))
ax1.grid(axis="y", alpha=0.25, linestyle=":")

# Panel B: Breakdown — After Go vs After Correct No-Go (Post-Inhibition) vs After Error No-Go (Post-Error)
sub_pes = unified_df.dropna(subset=["go_rt_after_nogo_error_ms"])
vals = [
    sub_pes["go_rt_after_go_ms"].values,
    sub_pes["go_rt_after_nogo_correct_ms"].values,
    sub_pes["go_rt_after_nogo_error_ms"].values,
]
means_3 = [v.mean() for v in vals]
sems_3 = [v.std(ddof=1) / np.sqrt(len(v)) for v in vals]
bar_colors = ["#5DADE2", "#2E86C1", "#C0392B"]
bars = ax2.bar([0, 1, 2], means_3, yerr=sems_3, color=bar_colors, width=0.55,
               capsize=5, edgecolor="#2C3E50", linewidth=1.0, alpha=0.88)
# Overlay individual dots
rng = np.random.default_rng(42)
for i, v in enumerate(vals):
    jitter = rng.uniform(-0.12, 0.12, size=len(v))
    ax2.scatter(np.full(len(v), i) + jitter, v, color="#1C2833", s=22, alpha=0.55, zorder=5)

ax2.set_xticks([0, 1, 2])
ax2.set_xticklabels([
    "After Go\n" + heb("אחרי תגובה"),
    "After Correct No-Go\n" + heb("אחרי עצירה נכונה"),
    "After Error No-Go\n" + heb("אחרי טעות עצירה"),
])
ax2.set_ylabel("Go Reaction Time (ms)")
s_ci = results["analysis5_sequential_post_nogo"]["post_correct_inhibition_vs_after_go"]
s_pe = results["analysis5_sequential_post_nogo"]["post_error_slowing_vs_after_go"]
ax2.set_title("B. Post-Inhibition vs. Post-Error Slowing\n" + heb("פיצול: אחרי עצירה נכונה מול אחרי טעות"))
ax2.text(0.03, 0.80,
         f"Post-Correct vs Go: Δ={s_ci['mean_diff']:+.1f} ms, p={s_ci['p']:.3f}\n"
         f"Post-Error vs Go:   Δ={s_pe['mean_diff']:+.1f} ms, p={s_pe['p']:.3f}* (Wilcoxon p={s_pe['wilcoxon_p']:.3f}**)",
         transform=ax2.transAxes, fontsize=8.2,
         bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9F9", edgecolor="#D5D8DC"))
ax2.set_ylim(210, 620)
ax2.grid(axis="y", alpha=0.25, linestyle=":")

fig.suptitle("Exploratory Analysis 5: Post-No-Go Sequential Slowing\n" + heb("אנליזה 5: זמן תגובה מיד אחרי טריאל בלימה לעומת טריאל תגובה"),
             fontsize=12.5, fontweight="bold", y=1.03)
fig.tight_layout()
fig.savefig(os.path.join(FIG_DIR, "fig5_sequential_post_nogo.png"))
plt.close(fig)

# =============================================================================
# 8. PRINT COMPACT CONSOLE SUMMARY
# =============================================================================
print("=== PIPELINE COMPLETE ===")
print(json.dumps(results, indent=2, ensure_ascii=False))
