"""Offline assertions for p1085. No network. Fixtures are byte-copies read 2026-12-13."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import class_gate as CG
import grant_norm as GN
import token_floor as TF

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
PASS = FAIL = 0


def ok(cond, label):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print("FAIL:", label)


def read(n):
    with open(os.path.join(FIX, n), encoding="utf-8") as f:
        return f.read()


carla = read("carla_LICENSE.txt")
tg = read("truckguard_LICENSE.txt")
devkit = read("truckscenes_devkit_LICENSE.txt")

# --- the bug, and the fix. Both directions. ------------------------------------------------
ok(GN.anchored_ws(carla) != GN.anchored_ws(tg), "p1077 anchored_ws MUST disagree on these two (the residual defect)")
ok(GN.para_ws(carla) == GN.para_ws(tg), "para_ws MUST agree (paragraph scope fixes it)")
ok(GN.grant_id(tg, "anchored_ws") == GN.MIT_GRANT_SHA12, "single-line notice reaches the anchor either way")
ok(GN.grant_id(carla, "anchored_ws") != GN.MIT_GRANT_SHA12, "wrapped notice MISSES the anchor under the fleet rule")
ok(GN.grant_id(carla, "para_ws") == GN.MIT_GRANT_SHA12, "wrapped notice REACHES the anchor under the fix")
ok(GN.holder_wraps(carla) is True, "CARLA HOLDER name wraps")
ok(GN.holder_wraps(tg) is False, "TruckGuard holder is one line")

# raw bytes differ while the grant is identical -> the whole point of normalising
ok(len(carla) != len(tg), "raw sizes differ")
ok(GN.grant_id(carla) == GN.grant_id(tg) == GN.MIT_GRANT_SHA12, "one grant, three ways in")

# --- holder: a licence names a GRANTOR, and the field does not ------------------------------
ok("Computer Vision Center" in (GN.holder(carla) or ""), "CARLA holder read from bytes")
ok("MAN Truck & Bus SE" in (GN.holder(devkit) or ""), "devkit holder is MAN, not TUM")
ok(GN.holder(carla).endswith("Barcelona (UAB)"), "holder is joined ACROSS the wrap, not truncated at it")

# p1077's constant carries a BYTE SIZE too; pase 41 requires executing it before citing it.
ok(len(GN.anchored_ws(tg)) == GN.MIT_GRANT_BYTES, "p1077's 1,032 B reproduces exactly on a 1-line holder")
ok(len(GN.anchored_ws(carla)) - GN.MIT_GRANT_BYTES == GN.HOLDER_WRAP_RESIDUAL,
   "the wrapped holder leaves exactly 17 B behind")
ok(len('Barcelona (UAB). ') == GN.HOLDER_WRAP_RESIDUAL, "and 17 B is exactly that orphan")

# --- family classification, including the short-notice case that makes fields NOASSERTION ---
ok(GN.classify(carla)[0] == "MIT", "CARLA is MIT")
fam, note = GN.classify(devkit, field_spdx="NOASSERTION")
ok(fam == "Apache-2.0", "devkit is Apache-2.0 by bytes though the field says NOASSERTION")
ok("SHORT NOTICE" in note, "short Apache notice is flagged as the NOASSERTION cause")
ok(GN.classify("GNU GENERAL PUBLIC LICENSE Version 3")[0] == "GPL", "GPL detected")
ok(GN.classify("hello world this is not a licence")[0] == "UNRESOLVED", "unknown stays UNRESOLVED")

# --- the class gate. Threshold tested from BOTH sides of the declared ceiling ---------------
CEIL = 2  # MEASURED on this plane: star ceiling of the real-truck tier (`truck blind spot`, 16 repos)
ok(CG.ego_class("ETSAuto", "ADAS applied in Euro Truck Simulator 2", 184, "MIT", CEIL) == "SIMULATED",
   "the 184-star truck ADAS is a GAME, not a product")
ok(CG.ego_class("truck-blindspot", "university prototype MQTT blind-spot warning", 1, "NOASSERTION", CEIL) == "EXERCISE",
   "university prototype is an exercise")
ok(CG.ego_class("MultiModal-TruckGuard", "multi-modal BEV perception for heavy truck blind-spot monitoring",
                1, "MIT", CEIL) == "EXERCISE", "AT the ceiling (1<=2) it is still an exercise")
ok(CG.ego_class("MultiModal-TruckGuard", "multi-modal BEV perception for heavy truck blind-spot monitoring",
                3, "MIT", CEIL) == "PRODUCT-TRUCK", "ABOVE the ceiling (3>2) with a usable licence it is a product")
ok(CG.ego_class("Pedestron", "generalizable pedestrian detection benchmarked on Cityscapes", 702, "Apache-2.0",
                CEIL) == "PRODUCT-CAR", "car-ego benchmark places the product in the car tier")
ok(CG.ego_class("RTCnet", "radar multi-class road user detection on a truck", 75, "GPL", CEIL) == "EXERCISE",
   "unusable licence cannot be a product however many stars")

# --- the ratio refuses to divide by an absence ----------------------------------------------
r = CG.class_ratio(1322, 0)
ok("ABSENCE" in r and "inf" not in r, "zero denominator returns an absence, not inf")
ok(CG.class_ratio(100, 50) == "2.0:1", "an ordinary ratio still divides")

# --- the control validator refuses the control THIS pass sealed by mistake ------------------
try:
    TF.validate_control("xochimilco", 33088)
    ok(False, "validator must REFUSE an attested token")
except ValueError as e:
    ok("ATTESTED" in str(e), "attested token refused with a reason")
try:
    TF.validate_control("vru", 0)
    ok(False, "validator must refuse a short token")
except ValueError as e:
    ok("too short" in str(e), "short token refused")
ok(TF.validate_control("zzqxwvjkbplmgh", 0) is True, "a genuinely unattested long token passes")

v, why = TF.control_verdict(1, ["cirosantilli/expired-domain-names-by-day-2021"])
ok(v == "CORPUS-ARTEFACT", "a hit inside a domain-name dump is a corpus artefact")
ok("wordlist" in why, "and the reason says why")
ok(TF.control_verdict(0, [])[0] == "CLEAN", "zero is clean")
ok(TF.control_verdict(4, ["some/real-repo"])[0] == "CHANNEL-SUSPECT",
   "non-zero outside an enumeration corpus IS a channel problem")

print(f"PASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
