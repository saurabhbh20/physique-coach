#!/usr/bin/env python3
"""Estimate daily calorie and protein targets, and add up a menu.

meals file: a JSON list such as [{"name": "2 eggs", "kcal": 145, "protein": 12}]
Results are starting estimates, not medical advice.
"""
import argparse
import json
import sys

ACTIVITY = {
    "sedentary": 1.3,   # sits most of the day, little training
    "light": 1.45,      # sits at work, trains 3 to 5 times a week
    "moderate": 1.6,    # on their feet for part of the day and trains
    "high": 1.8,        # physical job and regular training
}


def targets(sex, age, height_cm, weight_kg, activity, goal):
    if age < 18:
        raise ValueError("Under 18: see a professional for calorie targets.")
    if not (120 <= height_cm <= 230 and 30 <= weight_kg <= 300 and age <= 100):
        raise ValueError("Check the numbers: height in cm, weight in kg, age in years.")
    m2 = (height_cm / 100) ** 2
    bmi = weight_kg / m2
    if goal == "lose" and bmi < 18.5:
        raise ValueError("Already underweight: don't plan fat loss.")
    # Mifflin-St Jeor resting estimate
    rest = 10 * weight_kg + 6.25 * height_cm - 5 * age + (5 if sex == "male" else -161)
    maintain = rest * ACTIVITY[activity]
    kcal = {"gain": maintain + 250, "lean-gain": maintain + 100,
            "recomp": maintain, "lose": maintain * 0.82}[goal]
    notes = []
    if goal == "lose" and kcal < rest:
        kcal = rest
        notes.append("Raised to the resting estimate so the cut isn't too deep.")
    ref = min(weight_kg, 27 * m2)  # stops protein running away at high body weight
    return {"bmi": round(bmi, 1), "maintenance_kcal": round(maintain, -1),
            "target_kcal": round(kcal, -1),
            "protein_g": [round(1.6 * ref), round(2.2 * ref)],
            "minimum_fat_g": round(0.6 * ref), "notes": notes}


def add_up(items, kcal=None, protein=None):
    total_k = sum(float(i["kcal"]) for i in items)
    total_p = sum(float(i["protein"]) for i in items)
    out = {"kcal": round(total_k), "protein_g": round(total_p)}
    if kcal:
        out["kcal_vs_target"] = round(total_k - kcal)
        out["within_5_percent"] = abs(total_k - kcal) <= 0.05 * kcal
    if protein:
        out["protein_vs_target_g"] = round(total_p - protein)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("targets")
    t.add_argument("--sex", choices=["male", "female"], required=True)
    t.add_argument("--age", type=int, required=True)
    t.add_argument("--height-cm", type=float, required=True)
    t.add_argument("--weight-kg", type=float, required=True)
    t.add_argument("--activity", choices=ACTIVITY, required=True)
    t.add_argument("--goal", choices=["gain", "lean-gain", "recomp", "lose"], required=True)
    m = sub.add_parser("meals")
    m.add_argument("file")
    m.add_argument("--kcal", type=float)
    m.add_argument("--protein", type=float)
    a = p.parse_args()
    try:
        if a.cmd == "targets":
            r = targets(a.sex, a.age, a.height_cm, a.weight_kg, a.activity, a.goal)
        else:
            with open(a.file, encoding="utf-8") as f:
                r = add_up(json.load(f), a.kcal, a.protein)
    except (KeyError, TypeError):
        sys.exit("Error: each menu item needs a name, kcal and protein.")
    except (ValueError, OSError) as e:
        sys.exit(f"Error: {e}")
    print(json.dumps(r, indent=2))


if __name__ == "__main__":
    main()
