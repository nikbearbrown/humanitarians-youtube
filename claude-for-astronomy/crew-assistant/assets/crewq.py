"""crewq.py -- the crew's question budget, for Ep. 24 (*Bring It Aboard.*).

One crew day, n questions. A fraction f are LOOKUPS: the answer is written
down somewhere aboard (a procedure step, a torque value, where a spare is
stowed). The rest are JUDGMENT calls: someone has to decide.

Three ways to run the day:

    ASK THE GROUND for everything
        W_ground  = n (R + T)
    AN ASSISTANT WHOSE BRAIN IS ON EARTH (CIMON's design: every sentence
    went by satellite to a data centre in Frankfurt and back)
        W_cloud   = n [ f (R + t_a) + (1 - f)(R + T) ]
    THE SAME ASSISTANT, BRAIN ABOARD (Callisto's direction: Alexa built to
    run with no internet link)
        W_aboard  = n [ f t_a + (1 - f)(R + T) ]

R is the round-trip light-time, T the ground's own turnaround (hearing the
call, finding the answer, replying), t_a the assistant's answer time.

THE ASSUMPTIONS ARE ASSUMPTIONS and the film says so on screen: n = 20,
f = 0.9, t_a = 15 s, T = 5 min. None of them is a measured mission figure.
What the reel claims is the SHAPE, and the shape survives any reasonable
choice of them -- FACTCHECK F7 sweeps them to show it.

Distances are physics, not assumptions:
    the station talks to the ground through TDRS relays in geostationary
    orbit, so one way is at least up to GEO and back down: 2 x 35,786 km.
    That is a LOWER BOUND on light-time; ground networks add more.
    Moon: mean distance 384,400 km.
    Mars: 54.6 million km at the closest possible approach, about 401
    million km near conjunction.
"""

C_KM_S = 299_792.458

GEO_ALT_KM = 35_786.0
STATION_ONE_WAY_KM = 2.0 * GEO_ALT_KM          # up to the relay, down again
MOON_KM = 384_400.0
MARS_NEAR_KM = 54.6e6
MARS_FAR_KM = 401.0e6

N_Q = 20            # questions in a crew day                 (assumption)
F_LOOKUP = 0.9      # fraction that are lookups               (assumption)
T_ASSIST = 15.0     # s, the assistant finds and reads back   (assumption)
T_GROUND = 300.0    # s, the ground's own turnaround          (assumption)

PLACES = (
    ("station", STATION_ONE_WAY_KM),
    ("Moon", MOON_KM),
    ("Mars, nearest", MARS_NEAR_KM),
    ("Mars, farthest", MARS_FAR_KM),
)


def rtt_s(one_way_km):
    """Round-trip light-time, seconds."""
    return 2.0 * one_way_km / C_KM_S


def w_ground(R, n=N_Q, T=T_GROUND):
    return n * (R + T)


def w_cloud(R, n=N_Q, f=F_LOOKUP, ta=T_ASSIST, T=T_GROUND):
    return n * (f * (R + ta) + (1.0 - f) * (R + T))


def w_aboard(R, n=N_Q, f=F_LOOKUP, ta=T_ASSIST, T=T_GROUND):
    return n * (f * ta + (1.0 - f) * (R + T))


def lookups_s(n=N_Q, f=F_LOOKUP, ta=T_ASSIST):
    """The part of W_aboard spent on lookups."""
    return n * f * ta


def judgment_s(R, n=N_Q, f=F_LOOKUP, T=T_GROUND):
    """The part of W_aboard spent waiting on the ground for judgment calls."""
    return n * (1.0 - f) * (R + T)


def floor_fraction(f=F_LOOKUP):
    """However fast the assistant, W_aboard >= (1 - f) W_ground.

    Amdahl's law, for a crew: the questions it does not answer set the
    floor. With f = 0.9 the wait can never fall below a tenth.
    """
    return 1.0 - f


if __name__ == "__main__":
    print("assumptions: n=%d  f=%.2f  t_a=%.0f s  T=%.0f s"
          % (N_Q, F_LOOKUP, T_ASSIST, T_GROUND))
    print()
    print("%-16s %10s %12s %12s %12s" % ("", "R (s)", "ground", "cloud",
                                          "aboard"))
    for name, km in PLACES:
        R = rtt_s(km)
        print("%-16s %10.2f %9.1f min %9.1f min %9.1f min"
              % (name, R, w_ground(R) / 60, w_cloud(R) / 60,
                 w_aboard(R) / 60))
    R = rtt_s(MARS_FAR_KM)
    print()
    print("Mars farthest, brain aboard: lookups %.1f min, judgment %.1f min"
          % (lookups_s() / 60, judgment_s(R) / 60))
    print("judgment share of the wait: %.1f%%"
          % (100 * judgment_s(R) / w_aboard(R)))
    print("a 10x faster assistant saves %.2f min"
          % ((w_aboard(R) - w_aboard(R, ta=T_ASSIST / 10)) / 60))
    print("floor: %.0f%% of asking the ground" % (100 * floor_fraction()))
