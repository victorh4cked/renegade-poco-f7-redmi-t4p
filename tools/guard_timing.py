"""Offline G1 timing comparison. All durations are integer milliseconds.
Only summary values are used. No USB access, firmware, or raw logs.
"""

# XBL pair, confirmed ADB, Android boot complete
RUNS = (
    ("797-798", 23727, 42015),
    ("799-800", 20750, 38306),
    ("801-802", 21246, 37588),
    ("803-804", 26748, 43793),
    ("805-806", 24194, 41315),
    ("807-808", 24234, 41673),
)
BASELINES = (RUNS[0][1] - 3250, RUNS[1][1] - 250)


def residuals(adb_ms):
    """Two estimates relative to the controls, not a confidence interval."""
    return tuple(adb_ms - baseline for baseline in BASELINES)


if __name__ == "__main__":
    print("Pair     ADB_ms  Android_ms  residual_A_ms  residual_B_ms")
    for pair, adb, android in RUNS:
        a, b = residuals(adb)
        print(f"{pair} {adb:7} {android:11} {a:14} {b:14}")
    print("807-808 earlier unconfirmed USB event, sensitivity only:", residuals(23647))
    print("Timing does not prove execution or identify the active framebuffer.")
