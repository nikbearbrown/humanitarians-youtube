"""search.py -- the arithmetic of a drone meteorite search.

EXECUTABLE EVIDENCE (docs/EXECUTABLE-EVIDENCE.md). Every number this episode
says out loud is produced here and asserted in gen_search.py. Nothing is
quoted from a paper, and nothing is rounded by hand.

THE WHOLE EPISODE IS ONE CHAIN OF GEOMETRY:

    a camera at altitude h sees a ground sample distance   GSD = p * h / f
    a stone of width d is therefore                        n   = d / GSD
    motion blur caps the ground speed at                   v   = GSD / t_exp
    a survey covers, per second,                           R   = swath_eff * v
    so a field of area A takes                             T   = A / R

Both v and swath scale with h, so R ~ h^2 and T ~ 1/h^2 -- UNTIL the airframe
hits its own top speed, after which v is constant and T ~ 1/h. That kink is
the episode's falsification beat, and it is not an editorial choice: it comes
out of max() below.
"""
import math

# ---- the aircraft and its camera -------------------------------------------
# A commodity survey quadcopter with a 1-inch 20 MP sensor. These are the
# numbers a fellow could check against a spec sheet, not a fitted model.
PX_W, PX_H = 5472, 3648          # pixels
SENSOR_W_MM = 13.2               # 1" sensor, long edge
FOCAL_MM = 8.8                   # ~24 mm equivalent
PITCH_M = (SENSOR_W_MM / PX_W) / 1000.0     # metres per pixel on the sensor

EXPOSURE_S = 1.0 / 2000.0        # shutter
BLUR_BUDGET_PX = 1.0             # a moving image may smear at most one pixel
V_MAX_MS = 15.0                  # the airframe's own survey speed limit

SIDELAP = 0.20                   # neighbouring strips overlap by this much
FORWARD_OVERLAP = 0.70           # successive frames overlap by this much

# ---- the search -------------------------------------------------------------
AREA_KM2 = 20.0                  # predicted strewn field, fireball-network fit
STONE_M = 0.06                   # a 6 cm fragment -- a typical recoverable mass
WINDOW_H = 15.0                  # flyable hours before weather spoils the fall

# ---- model grades -----------------------------------------------------------
# A classifier is characterised here by ONE number: the fewest pixels across a
# stone at which it still recognises one. That is the only property of the
# model this episode uses, and it is the property that buys altitude.
GRADES = (16, 8, 4)


def gsd_m(h):
    """Ground sample distance in metres per pixel at altitude h."""
    return PITCH_M * h / (FOCAL_MM / 1000.0)


def pixels_on_stone(h, d=STONE_M):
    return d / gsd_m(h)


def altitude_for_pixels(n, d=STONE_M):
    """The highest altitude at which a stone of width d is still n pixels."""
    return d * (FOCAL_MM / 1000.0) / (PITCH_M * n)


def swath_m(h):
    """Ground width of one frame's long edge."""
    return PX_W * gsd_m(h)


def speed_ms(h):
    """Ground speed, blur-limited and then airframe-limited.

    BOTH LIMITS ARE REAL AND THE SMALLER ONE WINS. Dropping the airframe cap
    would make the episode's own scaling claim (T ~ 1/h^2) hold forever, which
    is the single most load-bearing falsehood this file could tell: the
    second halving of the model's pixel requirement pays HALF what the first
    one did, and that is beat B09.
    """
    return min(gsd_m(h) / EXPOSURE_S * BLUR_BUDGET_PX, V_MAX_MS)


def speed_is_capped(h):
    return gsd_m(h) / EXPOSURE_S * BLUR_BUDGET_PX > V_MAX_MS


def rate_m2_s(h):
    return swath_m(h) * (1.0 - SIDELAP) * speed_ms(h)


def rate_km2_h(h):
    return rate_m2_s(h) * 3600.0 / 1.0e6


def hours_for_area(h, area_km2=AREA_KM2):
    return area_km2 * 1.0e6 / rate_m2_s(h) / 3600.0


def frames(h, area_km2=AREA_KM2):
    """Images captured over the whole field at altitude h."""
    advance_m = (PX_H * gsd_m(h)) * (1.0 - FORWARD_OVERLAP)
    cell = swath_m(h) * (1.0 - SIDELAP) * advance_m
    return area_km2 * 1.0e6 / cell


def human_hours(n_frames, seconds_each=4.0):
    return n_frames * seconds_each / 3600.0


def candidates(n_frames, fp_per_frame=1.0 / 1000.0):
    return n_frames * fp_per_frame


def grade_table(area_km2=AREA_KM2, grades=GRADES):
    rows = []
    for n in grades:
        h = altitude_for_pixels(n)
        rows.append(dict(n_px=n, alt_m=h, gsd_cm=gsd_m(h) * 100.0,
                         speed_ms=speed_ms(h), capped=speed_is_capped(h),
                         rate_km2_h=rate_km2_h(h),
                         hours=hours_for_area(h, area_km2),
                         frames=frames(h, area_km2),
                         fits=hours_for_area(h, area_km2) <= WINDOW_H))
    return rows


if __name__ == "__main__":
    print("pitch         %.4f um" % (PITCH_M * 1e6))
    print("area          %.1f km2   stone %.0f cm   window %.0f h"
          % (AREA_KM2, STONE_M * 100, WINDOW_H))
    print()
    hdr = "  n_px   alt_m   gsd_cm   v_m/s  cap   km2/h    hours   frames   fits"
    print(hdr)
    for r in grade_table():
        print("  %4d  %6.2f   %6.3f  %6.2f  %-5s %6.3f  %7.2f  %7.0f   %s"
              % (r["n_px"], r["alt_m"], r["gsd_cm"], r["speed_ms"],
                 r["capped"], r["rate_km2_h"], r["hours"], r["frames"],
                 r["fits"]))
    print()
    f8 = frames(altitude_for_pixels(8))
    print("at 8 px: %.0f frames, %.1f human hours, %.0f candidates"
          % (f8, human_hours(f8), candidates(f8)))
    print("16->8 speedup %.3fx   8->4 speedup %.3fx"
          % (hours_for_area(altitude_for_pixels(16))
             / hours_for_area(altitude_for_pixels(8)),
             hours_for_area(altitude_for_pixels(8))
             / hours_for_area(altitude_for_pixels(4))))
    print("speed cap bites above h = %.2f m"
          % (V_MAX_MS * EXPOSURE_S / BLUR_BUDGET_PX / (PITCH_M / (FOCAL_MM / 1000.0))))
