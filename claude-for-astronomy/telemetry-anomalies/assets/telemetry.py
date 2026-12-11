"""telemetry.py -- the statistics of watching thousands of channels at once.

Ep. 21, *Ask It Five Times.*

Everything the episode says on screen is computed here. Nothing is a stock
figure typed in by hand.

WHAT IS EXACT AND WHAT IS A MODEL
  EXACT   the false-alarm arithmetic. Given a per-sample false-positive rate
          alpha and S samples a day, the expected count is S*alpha, and for
          an m-of-m consecutive rule on independent samples it is
          S*alpha**m. Both are arithmetic, not simulation, and the toy run
          only CONFIRMS them.
  EXACT   alpha(k) = erfc(k/sqrt(2)) -- the two-sided normal tail. No
          approximation, no table.
  MODEL   that residuals are independent and standard normal after a
          per-channel baseline is removed. Real telemetry is autocorrelated
          and heavy-tailed, which makes the flood WORSE, not better: the
          episode's numbers are the optimistic end.
  MODEL   the fault itself -- a linear drift on one channel. It exists so
          "detected" and "not detected" are visible, and the only claims made
          from it are about DETECTION TIME, which is what B09 is for.

THE ASYMMETRY THE EPISODE TURNS ON, stated once here:
  raising the threshold divides the false alarms by a lot and divides the
  sensitivity too; asking the SAME question m times in a row raises the false
  alarms to the m-th power while a real, persistent fault still answers yes
  every time. One is a trade. The other is nearly free -- and what it does
  cost is TIME, which is B09.
"""
import math

import numpy as np

# ── The spacecraft, as a set of numbers ──────────────────────────────────────
N_CHANNELS = 2500          # housekeeping channels on a large science probe
DT_S = 10.0                # seconds between samples on each channel
SEC_DAY = 86400.0


def samples_per_channel_day(dt_s=DT_S):
    return SEC_DAY / dt_s


def samples_per_day(n_channels=N_CHANNELS, dt_s=DT_S):
    """Every number in this episode starts here: how many chances to be wrong."""
    return n_channels * samples_per_channel_day(dt_s)


# ── The detector ─────────────────────────────────────────────────────────────
def alpha(k):
    """Two-sided normal tail probability beyond k sigma.

    erfc(k/sqrt(2)) exactly, not a lookup and not 1-Phi computed by
    subtraction -- at k = 6 that subtraction loses every significant digit
    it has, and k = 6 is one of the thresholds on screen.
    """
    return math.erfc(k / math.sqrt(2.0))


def false_alarms_per_day(k, m=1, n_channels=N_CHANNELS, dt_s=DT_S):
    """Expected false alarms a day at k sigma with an m-of-m consecutive rule.

    m = 1 is the plain threshold. For m > 1 the samples are taken as
    independent, which is the OPTIMISTIC assumption: real residuals are
    autocorrelated, so consecutive exceedances are more likely than
    alpha**m and the true collapse is smaller than this. Stated as a bound
    in FACTCHECK rather than quietly presented as exact.
    """
    return samples_per_day(n_channels, dt_s) * (alpha(k) ** m)


def precision(k, m=1, real_faults_per_day=1.0, n_channels=N_CHANNELS,
              dt_s=DT_S):
    """TP / (TP + FP) -- the share of alarms that are worth waking up for."""
    fp = false_alarms_per_day(k, m, n_channels, dt_s)
    return real_faults_per_day / (real_faults_per_day + fp)


# ── The fault, and how long it takes to see it ───────────────────────────────
def drift_channel(hours=12.0, onset_h=4.0, rate_sigma_per_h=0.55,
                  dt_s=DT_S, seed=2101):
    """One channel: unit-variance noise, then a linear drift from `onset_h`.

    Returns (t_hours, value). The drift rate is the only thing that sets how
    long detection takes, so it is a named parameter and FACTCHECK quotes it.
    """
    rng = np.random.default_rng(seed)
    n = int(hours * 3600.0 / dt_s)
    t = np.arange(n) * dt_s / 3600.0
    x = rng.standard_normal(n)
    ramp = np.clip(t - onset_h, 0.0, None) * rate_sigma_per_h
    return t, x + ramp


def quiet_channels(count, hours=12.0, dt_s=DT_S, seed=2102):
    """`count` channels of pure noise, for the wall the fault hides in."""
    rng = np.random.default_rng(seed)
    n = int(hours * 3600.0 / dt_s)
    return rng.standard_normal((count, n))


def first_detection_h(t, x, k, m=1, after_h=None):
    """Hours at which an m-of-m consecutive k-sigma rule first fires.

    Returns None if it never fires. The m-th sample of the run is when the
    `after_h` starts the clock at the fault's onset. IT IS NOT OPTIONAL
    BOOKKEEPING: at k = 3 a pure-noise channel crosses every few minutes, so
    without it the "detection time" of a fault that has not started yet comes
    back as 0.3 h -- a false alarm scored as a detection.

    The m-th sample of the run is when the rule fires, which is the honest reading: you cannot act on a run of m
    until you have seen all m of them. That is where B09's latency comes
    from -- it is not an extra penalty bolted on, it is the definition.
    """
    hot = np.abs(x) >= k
    run = 0
    for i, h in enumerate(hot):
        if after_h is not None and t[i] < after_h:
            run = 0
            continue
        run = run + 1 if h else 0
        if run >= m:
            return float(t[i])
    return None


def step_channel(hours=12.0, onset_h=4.0, size_sigma=6.0, dt_s=DT_S,
                 seed=2103):
    """A fault that arrives all at once instead of creeping.

    The counter-example B09 needs: for a drift, waiting m samples costs
    almost nothing, because the drift keeps rising while you wait. For a
    step, the whole cost of the rule is paid as pure delay.
    """
    rng = np.random.default_rng(seed)
    n = int(hours * 3600.0 / dt_s)
    t = np.arange(n) * dt_s / 3600.0
    x = rng.standard_normal(n)
    x[t >= onset_h] += size_sigma
    return t, x
