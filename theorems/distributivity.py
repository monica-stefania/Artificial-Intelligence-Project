from models import rule, predicate
from theorems import Case, Theorem


def distributivity_direct() -> Theorem:
    rules = [
        rule("D1", ["In(?x, AB)"], "In(?x, A)"),
        rule("D2", ["In(?x, AB)"], "In(?x, B)"),
        rule("D3", ["In(?x, AC)"], "In(?x, A)"),
        rule("D4", ["In(?x, AC)"], "In(?x, C)"),
        rule("D5", ["In(?x, B)"], "In(?x, BC)"),
        rule("D6", ["In(?x, C)"], "In(?x, BC)"),
        rule("D7", ["In(?x, A)", "In(?x, BC)"], "In(?x, R)"),
    ]
    cases = [
        Case(
            label="Cazul 1: c in A ^ B",
            facts=[predicate("In(c, AB)")],
            goal=predicate("In(c, R)"),
            note="c in (A^B) U (A^C) inseamna c in A^B SAU c in A^C (disjunctie -> doua cazuri)",
        ),
        Case(
            label="Cazul 2: c in A ^ C",
            facts=[predicate("In(c, AC)")],
            goal=predicate("In(c, R)"),
        ),
    ]
    return Theorem(
        name="Distributivitate (directa)",
        statement="(A ^ B) U (A ^ C) <= A ^ (B U C)",
        rules=rules,
        cases=cases,
    )


def distributivity_inverse() -> Theorem:
    rules = [
        rule("E1", ["In(?x, R)"], "In(?x, A)"),
        rule("E2", ["In(?x, R)"], "In(?x, BC)"),
        rule("E3", ["In(?x, A)", "In(?x, B)"], "In(?x, AB)"),
        rule("E4", ["In(?x, A)", "In(?x, C)"], "In(?x, AC)"),
        rule("E5", ["In(?x, AB)"], "In(?x, L)"),
        rule("E6", ["In(?x, AC)"], "In(?x, L)"),
    ]
    cases = [
        Case(
            label="Cazul 1: c in A ^ (B U C) si c in B",
            facts=[predicate("In(c, R)"), predicate("In(c, B)")],
            goal=predicate("In(c, L)"),
            note="c in B U C inseamna c in B SAU c in C (disjunctie -> doua cazuri)",
        ),
        Case(
            label="Cazul 2: c in A ^ (B U C) si c in C",
            facts=[predicate("In(c, R)"), predicate("In(c, C)")],
            goal=predicate("In(c, L)"),
        ),
    ]
    return Theorem(
        name="Distributivitate (inversa)",
        statement="A ^ (B U C) <= (A ^ B) U (A ^ C)",
        rules=rules,
        cases=cases,
    )


def distributivity_negative() -> Theorem:
    rules = [
        rule("D5", ["In(?x, B)"], "In(?x, BC)"),
        rule("D7", ["In(?x, A)", "In(?x, BC)"], "In(?x, R)"),
    ]
    cases = [
        Case(
            label="Test negativ: B <= A ^ (B U C) (trebuie sa esueze)",
            facts=[predicate("In(c, B)")],
            goal=predicate("In(c, R)"),
            note="Afirmatie falsa: c in B implica c in B U C, dar nu implica c in A",
        ),
    ]
    return Theorem(
        name="Distributivitate (test negativ)",
        statement="B <= A ^ (B U C)",
        rules=rules,
        cases=cases,
    )