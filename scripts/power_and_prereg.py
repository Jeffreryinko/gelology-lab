#!/usr/bin/env python3
"""
GELOLOGY_LAB V1.0 — Monte Carlo Power & Pre-registration Verification for EXP-0001 ~ EXP-0006
Uses Python stdlib only to simulate statistical power under planned sample sizes (alpha=0.05).
"""

import json
import math
import random
import statistics
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
OUT_PATH = ROOT_DIR / "raw" / "simulations" / "power_analysis.json"


def normal_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def simulate_two_group_power(n_per_group: int, cohen_d: float, trials: int = 2000, seed: int = 42) -> float:
    rng = random.Random(seed)
    hits = 0
    for _ in range(trials):
        g1 = [rng.gauss(0.0, 1.0) for _ in range(n_per_group)]
        g2 = [rng.gauss(cohen_d, 1.0) for _ in range(n_per_group)]
        m1, m2 = statistics.mean(g1), statistics.mean(g2)
        v1, v2 = statistics.variance(g1), statistics.variance(g2)
        se = math.sqrt((v1 + v2) / n_per_group)
        if se > 0:
            z = abs(m2 - m1) / se
            if z >= 1.96:
                hits += 1
    return round(hits / trials, 4)


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    specs = [
        {"exp_id": "EXP-0001", "hypothesis": "HY-0001", "total_n": 159, "groups": 3, "n_per_cell": 53, "target_d": 0.55},
        {"exp_id": "EXP-0002", "hypothesis": "HY-0002", "total_n": 180, "groups": 6, "n_per_cell": 30, "target_d": 0.75},
        {"exp_id": "EXP-0003", "hypothesis": "HY-0003", "total_n": 120, "groups": 4, "n_per_cell": 30, "target_d": 0.75},
        {"exp_id": "EXP-0004", "hypothesis": "HY-0004", "total_n": 48, "groups": 1, "n_per_cell": 48, "target_d": 0.45},
        {"exp_id": "EXP-0005", "hypothesis": "HY-0005", "total_n": 600, "groups": 2, "n_per_cell": 300, "target_d": 0.25},
        {"exp_id": "EXP-0006", "hypothesis": "HY-0006", "total_n": 120, "groups": 2, "n_per_cell": 60, "target_d": 0.52},
    ]
    results = []
    for s in specs:
        pwr = simulate_two_group_power(s["n_per_cell"], s["target_d"])
        s["simulated_power_alpha_0_05"] = pwr
        s["adequate_power_80"] = pwr >= 0.80
        results.append(s)
        print(f"{s['exp_id']} ({s['hypothesis']}): N={s['total_n']} (n/cell={s['n_per_cell']}), d={s['target_d']} -> power={pwr:.4f} [{'PASS' if pwr>=0.80 else 'WARN'}]")

    OUT_PATH.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    main()
