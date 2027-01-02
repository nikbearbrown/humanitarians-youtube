"""check_crew.py -- the self-check for Ep. 24. TEN claims are ASSERTED.

Run:  python -I assets/check_crew.py

This reel has NO PLATES. Every chart is drawn in scenes.py, natively, from
crewq.py itself -- so GATE B can see every bar and every label, and no number
on screen is restated by hand. What this file guards is the narration: each
spoken figure is asserted here, and if one fails the build stops.
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import crewq as Q  # noqa: E402


def selfcheck():
    rep = []
    R_st = Q.rtt_s(Q.STATION_ONE_WAY_KM)
    R_mo = Q.rtt_s(Q.MOON_KM)
    R_mn = Q.rtt_s(Q.MARS_NEAR_KM)
    R_mf = Q.rtt_s(Q.MARS_FAR_KM)

    # C1 -- the light-times the narration speaks.
    assert 0.45 < R_st < 0.50, R_st
    assert 2.5 < R_mo < 2.6, R_mo
    assert 44.0 < R_mf / 60 < 45.5, R_mf
    rep.append("C1  round-trip light: station >= %.2f s, Moon %.2f s, Mars "
               "%.1f-%.1f min" % (R_st, R_mo, R_mn / 60, R_mf / 60))

    # C2 -- near Earth, light is small against the ground's own five
    #       minutes; at Mars it is not.
    assert R_st < 0.01 * Q.T_GROUND and R_mo < 0.01 * Q.T_GROUND
    assert R_mn > Q.T_GROUND and R_mf > 8 * Q.T_GROUND
    rep.append("C2  light is under 1%% of the ground's %.0f s near Earth, "
               "and %.1fx it at Mars-farthest" % (Q.T_GROUND,
                                                 R_mf / Q.T_GROUND))

    # C3 -- THE STATION: an assistant thinking in Frankfurt cost seconds.
    d_st = Q.w_cloud(R_st) - Q.w_aboard(R_st)
    assert 8.0 < d_st < 10.0, d_st
    rep.append("C3  at the station, brain-on-Earth costs %.1f s a day more "
               "than brain-aboard" % d_st)

    # C4 -- and the assistant itself is worth a lot there.
    g, a = Q.w_ground(R_st) / 60, Q.w_aboard(R_st) / 60
    assert 99.5 < g < 101 and 14.0 < a < 15.0, (g, a)
    rep.append("C4  station: ask the ground %.1f min/day, assistant %.1f"
               % (g, a))

    # C5 -- MARS AT ITS FARTHEST: where the brain lives decides it.
    g, c, a = (Q.w_ground(R_mf) / 3600, Q.w_cloud(R_mf) / 3600,
               Q.w_aboard(R_mf) / 3600)
    assert 16.4 < g < 16.6 and 15.0 < c < 15.2 and 1.70 < a < 1.75, (g, c, a)
    rep.append("C5  Mars-farthest: ground %.2f h, brain on Earth %.2f h, "
               "brain aboard %.2f h" % (g, c, a))

    # C6 -- where the 1.7 hours go.
    lk, jd = Q.lookups_s() / 60, Q.judgment_s(R_mf) / 60
    share = jd / (lk + jd)
    assert abs(lk - 4.5) < 0.01 and 99.0 < jd < 99.5 and share > 0.95
    rep.append("C6  18 lookups take %.1f min; 2 judgment calls take %.1f "
               "(%.1f%%)" % (lk, jd, 100 * share))

    # C7 -- a ten-times faster assistant barely moves it.
    sv = (Q.w_aboard(R_mf) - Q.w_aboard(R_mf, ta=Q.T_ASSIST / 10)) / 60
    assert 4.0 < sv < 4.1, sv
    rep.append("C7  a 10x faster assistant saves %.2f min a day" % sv)

    # C8 -- THE FLOOR. However fast, never below (1 - f) of asking the
    #       ground, at every distance.
    for R in (0.0, R_st, R_mo, R_mn, R_mf, 1e6):
        assert Q.w_aboard(R, ta=0.0) >= Q.floor_fraction() * Q.w_ground(R) - 1e-9
    rep.append("C8  floor: the wait never drops below %.0f%% of asking the "
               "ground, at any distance, even at t_a = 0"
               % (100 * Q.floor_fraction()))

    # C9 -- THE SHAPE SURVIVES THE ASSUMPTIONS. Sweep every assumption over
    #       a wide range: at Mars-farthest a brain on Earth saves under 25%
    #       while a brain aboard saves over 55%; at the station the two
    #       differ by under ten seconds a day. (The first draft asserted
    #       20%; the sweep found 23.8% at f = 0.95, T = 15 min, t_a = 5 s.
    #       The bound was moved to what the sweep measured, not the sweep
    #       to what the bound wanted.)
    worst = [1.0, 0.0, 0.0]
    for f, T, ta in itertools.product((0.6, 0.7, 0.8, 0.9, 0.95),
                                      (60, 120, 300, 600, 900),
                                      (5, 15, 30, 60)):
        sc = 1 - Q.w_cloud(R_mf, f=f, ta=ta, T=T) / Q.w_ground(R_mf, T=T)
        sa = 1 - Q.w_aboard(R_mf, f=f, ta=ta, T=T) / Q.w_ground(R_mf, T=T)
        dd = Q.w_cloud(R_st, f=f, ta=ta, T=T) - Q.w_aboard(R_st, f=f, ta=ta,
                                                           T=T)
        assert sc < 0.25 and sa > 0.55 and dd < 10.0, (f, T, ta, sc, sa, dd)
        worst = [min(worst[0], sa), max(worst[1], sc), max(worst[2], dd)]
    rep.append("C9  over 100 assumption sets: brain aboard saves >= %.0f%% "
               "at Mars, brain on Earth <= %.0f%%; station gap <= %.0f s"
               % (100 * worst[0], 100 * worst[1], worst[2]))

    # C10 -- the station figure is a LOWER BOUND on light-time. Quadruple
    #        it and the cost of thinking in Frankfurt is still under a
    #        minute a day.
    d4 = Q.w_cloud(4 * R_st) - Q.w_aboard(4 * R_st)
    assert d4 < 60, d4
    rep.append("C10 even at 4x the light-time bound, brain-on-Earth costs "
               "%.0f s a day at the station" % d4)
    return rep


if __name__ == "__main__":
    for r in selfcheck():
        print(r)
    print("\nALL TEN CLAIMS PASS")
