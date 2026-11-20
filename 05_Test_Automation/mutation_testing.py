"""
Mutation Testing Framework for ParkSmart Core Logic.
Implements syllabus requirements for Unit V: Mutation Testing.
Generates mutants using:
1. ROR (Relational Operator Replacement)
2. AOR (Arithmetic Operator Replacement)
3. CBR (Conditional Boundary Replacement)
"""
import time

def original_calculate_bill(duration_hours, hourly_rate, min_charge):
    """Original implementation under test."""
    raw = duration_hours * hourly_rate
    if raw < min_charge:
        return min_charge
    return round(raw, 2)

def original_is_expired(arrival_minutes, current_minutes, hold_window=15):
    """Original hold window check."""
    elapsed = current_minutes - arrival_minutes
    if elapsed >= hold_window:
        return True
    return False

# Mutants for calculate_bill
def mutant_bill_1_ror(duration_hours, hourly_rate, min_charge):
    """Mutant 1 (ROR): if raw <= min_charge instead of <"""
    raw = duration_hours * hourly_rate
    if raw <= min_charge:  # Mutated < to <=
        return min_charge
    return round(raw, 2)

def mutant_bill_2_aor(duration_hours, hourly_rate, min_charge):
    """Mutant 2 (AOR): raw = duration_hours + hourly_rate instead of *"""
    raw = duration_hours + hourly_rate  # Mutated * to +
    if raw < min_charge:
        return min_charge
    return round(raw, 2)

def mutant_bill_3_return_zero(duration_hours, hourly_rate, min_charge):
    """Mutant 3 (SDL): statement deletion / returns 0"""
    return 0.0

# Mutants for is_expired
def mutant_expired_1_cbr(arrival_minutes, current_minutes, hold_window=15):
    """Mutant 4 (CBR): if elapsed > hold_window instead of >="""
    elapsed = current_minutes - arrival_minutes
    if elapsed > hold_window:  # Mutated >= to >
        return True
    return False

def mutant_expired_2_ror(arrival_minutes, current_minutes, hold_window=15):
    """Mutant 5 (ROR): if elapsed <= hold_window instead of >="""
    elapsed = current_minutes - arrival_minutes
    if elapsed <= hold_window:  # Inverted condition
        return True
    return False

def mutant_expired_3_aor(arrival_minutes, current_minutes, hold_window=15):
    """Mutant 6 (AOR): elapsed = current_minutes + arrival_minutes"""
    elapsed = current_minutes + arrival_minutes  # Mutated - to +
    if elapsed >= hold_window:
        return True
    return False

# Test Suite for Kill Evaluation
TEST_CASES_BILL = [
    (0.0, 20.0, 25.0, 25.0),    # Duration 0 -> min charge
    (1.0, 20.0, 25.0, 25.0),    # Duration 1 -> 20 < 25 -> min charge
    (2.0, 20.0, 25.0, 40.0),    # Duration 2 -> 40 > 25 -> 40.0
    (3.5, 30.0, 20.0, 105.0),   # Duration 3.5 -> 105.0
]

TEST_CASES_EXPIRED = [
    (0, 14, False),  # 14 mins elapsed -> not expired
    (0, 15, True),   # 15 mins exact -> expired
    (0, 16, True),   # 16 mins -> expired
    (10, 20, False), # 10 mins elapsed -> not expired
]

def run_tests_on_bill(func):
    for dur, rate, min_c, expected in TEST_CASES_BILL:
        if func(dur, rate, min_c) != expected:
            return False  # Failed test -> Mutant Killed!
    return True  # All passed -> Mutant Survived

def run_tests_on_expired(func):
    for arr, cur, expected in TEST_CASES_EXPIRED:
        if func(arr, cur) != expected:
            return False  # Failed test -> Mutant Killed!
    return True  # All passed -> Mutant Survived

def run_mutation_analysis():
    mutants = [
        ("Mutant 1 (Bill ROR: raw <= min_charge)", mutant_bill_1_ror, run_tests_on_bill),
        ("Mutant 2 (Bill AOR: duration + rate)", mutant_bill_2_aor, run_tests_on_bill),
        ("Mutant 3 (Bill SDL: zero return)", mutant_bill_3_return_zero, run_tests_on_bill),
        ("Mutant 4 (Expiry CBR: elapsed > hold_window)", mutant_expired_1_cbr, run_tests_on_expired),
        ("Mutant 5 (Expiry ROR: elapsed <= hold_window)", mutant_expired_2_ror, run_tests_on_expired),
        ("Mutant 6 (Expiry AOR: current + arrival)", mutant_expired_3_aor, run_tests_on_expired),
    ]
    
    total = len(mutants)
    killed = 0
    survived = 0
    
    print("=" * 60)
    print("MUTATION TESTING REPORT - PARKSMART CORE MODULES")
    print("=" * 60)
    
    for name, mut_func, test_runner in mutants:
        passed = test_runner(mut_func)
        if not passed:
            print(f"[KILLED]   {name}")
            killed += 1
        else:
            print(f"[SURVIVED] {name}")
            survived += 1
            
    mutation_score = (killed / total) * 100
    print("-" * 60)
    print(f"Total Mutants: {total}")
    print(f"Killed Mutants: {killed}")
    print(f"Survived Mutants: {survived}")
    print(f"Mutation Score: {mutation_score:.2f}%")
    print("=" * 60)
    return total, killed, survived, mutation_score

if __name__ == "__main__":
    run_mutation_analysis()
