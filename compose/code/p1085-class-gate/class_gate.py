"""p1085 — the CLASS GATE: three ego classes, and the top of the heavy-vehicle tier is a video game.

`education` p1083 established that a census must separate the EXERCISE from the PRODUCT or it
measures classrooms instead of markets, and nominated the automotive equivalent explicitly
("your equivalent is the final-year CAN-bus simulator or toy ADAS project"). It reproduced, and
this plane needs a THIRD class the fleet has not had to name before: the SIMULATED EGO.

UN R159 (MOIS) and UN R158 (reversing detection) bind N2/N3 trucks and M2/M3 buses. The open
corpus is overwhelmingly mounted on a passenger car -- and the most-starred artefact that drives
a truck drives it inside Euro Truck Simulator 2.
"""

EXERCISE_MARKERS = (
    "final year", "final-year", "mini project", "miniproject", "pitch-a-thon", "hackathon",
    "university project", "course project", "semester", "mid term", "midterm", "assignment",
    "prototype", "practice", "demo for", "learning project", "my first",
)
SIM_MARKERS = (
    "euro truck simulator", "ets2", "ets 2", "american truck simulator", "ats",
    "simulator game", "game mod", "carla", "beamng", "assetto", "gta",
)
TRUCK_EGO_MARKERS = (
    "truck", "lorry", "hgv", "heavy commercial", "heavy vehicle", "heavy-duty", "trailer",
    "bus", "coach", "cabover", "semi-trailer", "articulated",
)
CAR_EGO_MARKERS = ("kitti", "nuscenes", "waymo", "bdd100k", "cityscapes", "passenger car", "sedan")


def _hit(text, markers):
    t = (text or "").lower()
    return [m for m in markers if m in t]


def ego_class(name, description, stars, licence_family, exercise_ceiling):
    """Classify one repository. `exercise_ceiling` must be MEASURED on this plane and DECLARED.

    Returns one of: EXERCISE, SIMULATED, PRODUCT-TRUCK, PRODUCT-CAR, UNPLACED.
    """
    text = f"{name} {description}"
    if _hit(text, SIM_MARKERS):
        return "SIMULATED"
    if _hit(text, EXERCISE_MARKERS):
        return "EXERCISE"
    usable = licence_family in ("MIT", "Apache-2.0", "BSD-3-Clause")
    if not usable or stars <= exercise_ceiling:
        # Below the declared ceiling a repo is indistinguishable from an exercise.
        return "EXERCISE"
    if _hit(text, TRUCK_EGO_MARKERS):
        return "PRODUCT-TRUCK"
    if _hit(text, CAR_EGO_MARKERS):
        return "PRODUCT-CAR"
    return "UNPLACED"


def class_ratio(car_products, truck_products):
    """The gate, as one number. Returns a STRING, never a float, when the denominator is zero.

    A ratio against zero is not a large ratio, it is an absence, and printing `inf` has twice
    been read downstream as a measurement. This is the `p1083` unit-discipline rule applied to
    a quotient.
    """
    if truck_products == 0:
        return f"{car_products}:0 (ABSENCE, not a ratio - do not order against it)"
    return f"{car_products / truck_products:.1f}:1"
