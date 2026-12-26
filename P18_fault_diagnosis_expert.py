# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Practical 18: Rule-based Expert System for Fault Diagnosis (car trouble)
using IF-THEN production rules and forward chaining.

Run:  python P18_fault_diagnosis_expert.py        (demo cases)
      python P18_fault_diagnosis_expert.py -i     (ask the user)
"""
import sys

# Production rules:  (rule_id, {conditions}, conclusion)
RULES = [
    ("R1", {"engine_wont_crank", "lights_dim"},                     "battery_weak"),
    ("R2", {"engine_wont_crank", "clicking_sound"},                 "battery_weak"),
    ("R3", {"battery_weak", "battery_old"},                         "replace_battery"),
    ("R4", {"battery_weak", "engine_wont_crank"},                   "recharge_or_jumpstart"),
    ("R5", {"engine_cranks", "wont_start", "fuel_gauge_empty"},     "out_of_fuel"),
    ("R6", {"engine_cranks", "wont_start", "smell_of_petrol"},      "flooded_engine"),
    ("R7", {"engine_cranks", "wont_start", "no_spark"},             "faulty_spark_plugs"),
    ("R8", {"engine_overheating", "coolant_low"},                   "coolant_leak"),
    ("R9", {"engine_overheating", "fan_not_working"},               "faulty_cooling_fan"),
    ("R10", {"steering_pulls", "uneven_tyre_wear"},                 "wheel_alignment_needed"),
    ("R11", {"squealing_when_braking", "brake_pedal_soft"},         "worn_brake_pads"),
    ("R12", {"coolant_leak"},                                       "visit_mechanic"),
    ("R13", {"faulty_spark_plugs"},                                 "replace_spark_plugs"),
    ("R14", {"out_of_fuel"},                                        "refuel_vehicle"),
]

ADVICE = {
    "replace_battery": "Replace the battery.",
    "recharge_or_jumpstart": "Recharge or jump-start the battery.",
    "refuel_vehicle": "Add fuel to the tank.",
    "flooded_engine": "Wait 15 minutes, then try starting with the accelerator fully pressed.",
    "replace_spark_plugs": "Replace the spark plugs.",
    "faulty_cooling_fan": "Repair or replace the radiator fan.",
    "visit_mechanic": "Take the car to a mechanic to repair the coolant leak.",
    "wheel_alignment_needed": "Get wheel alignment and balancing done.",
    "worn_brake_pads": "Replace the brake pads immediately (safety critical).",
}

SYMPTOMS = sorted({c for _, conds, _ in RULES for c in conds} - {r[2] for r in RULES})


def forward_chain(facts):
    facts, fired, changed = set(facts), [], True
    while changed:
        changed = False
        for rid, conds, concl in RULES:
            if conds <= facts and concl not in facts:
                facts.add(concl)
                fired.append((rid, conds, concl))
                changed = True
    return facts, fired


def diagnose(name, symptoms):
    print(f"\n--- Case: {name} ---")
    print("Symptoms:", ", ".join(sorted(symptoms)))
    facts, fired = forward_chain(symptoms)
    if not fired:
        print("No rule matched - need more information / consult a mechanic.")
        return
    for rid, conds, concl in fired:
        print(f"  {rid}: IF {' AND '.join(sorted(conds))} THEN {concl}")
    print("Advice:")
    for f in sorted(facts):
        if f in ADVICE:
            print("   *", ADVICE[f])


def interactive():
    present = set()
    print("Answer y/n for each symptom:")
    for s in SYMPTOMS:
        if input(f"  {s.replace('_', ' ')}? ").strip().lower().startswith("y"):
            present.add(s)
    diagnose("User input", present)


def main():
    if "-i" in sys.argv:
        interactive()
        return
    diagnose("Dead battery", {"engine_wont_crank", "lights_dim", "battery_old"})
    diagnose("Empty tank", {"engine_cranks", "wont_start", "fuel_gauge_empty"})
    diagnose("Overheating", {"engine_overheating", "coolant_low"})
    diagnose("Braking trouble", {"squealing_when_braking", "brake_pedal_soft"})
    diagnose("Unknown symptom", {"strange_smell"})


if __name__ == "__main__":
    main()
