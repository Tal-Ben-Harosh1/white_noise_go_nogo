import csv
import random

# Settings
n_total = 120
num_go = int(round(n_total * 0.80))  # 96 'O' (Go)
num_nogo = n_total - num_go            # 24 'X' (No-Go)
max_x_in_a_row = 2                 # Never more than 2 'X' in a row

stim_dur_range = (0.3, 0.5)        # Stimulus duration (seconds)
interval_range = (1.4, 1.7)        # Interval / jitter range (seconds)

def has_valid_streaks(seq, max_x=2):
    return ("X" * (max_x + 1)) not in "".join(seq)

def generate_conditions_csv(filename, seed, mode="soa"):
    """
    mode="soa": Total time from stimulus onset to next stimulus onset is 1.4-1.7s.
    mode="isi": Blank time between stimulus offset and next stimulus onset is 1.4-1.7s.
    """
    rng = random.Random(seed)

    # First 2 trials are always 'O'; shuffle the rest until no > max_x_in_a_row 'X's appear
    remaining = ["O"] * (num_go - 2) + ["X"] * num_nogo
    while True:
        rng.shuffle(remaining)
        stimuli = ["O", "O"] + remaining
        if has_valid_streaks(stimuli, max_x=max_x_in_a_row):
            break

    # Sanity checks
    assert len(stimuli) == n_total
    assert stimuli[:2] == ["O", "O"]
    assert stimuli.count("O") == num_go and stimuli.count("X") == num_nogo
    assert ("X" * (max_x_in_a_row + 1)) not in "".join(stimuli)

    rows = []
    for stim in stimuli:
        stim_dur = round(rng.uniform(*stim_dur_range), 3)
        interval = round(rng.uniform(*interval_range), 3)

        if mode == "soa":
            trial_dur = interval
            blank_dur = round(trial_dur - stim_dur, 3)
        else:  # mode == "isi"
            blank_dur = interval
            trial_dur = round(stim_dur + blank_dur, 3)

        rows.append({
            "stimulus": stim,
            "trial_type": "go" if stim == "O" else "nogo",
            "corrAns": "space" if stim == "O" else "None",
            "stim_dur": stim_dur,
            "blank_dur": blank_dur,
            "trial_dur": trial_dur,
        })

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["stimulus", "trial_type", "corrAns", "stim_dur", "blank_dur", "trial_dur"]
        )
        writer.writeheader()
        writer.writerows(rows)

    print(
        f"Saved {len(rows)} trials ({num_go} O, {num_nogo} X, max {max_x_in_a_row} X in a row) "
        f"to {filename} (seed={seed})"
    )

generate_conditions_csv("block1_trials.csv", seed=42, mode="soa")
generate_conditions_csv("block2_trials.csv", seed=43, mode="soa")