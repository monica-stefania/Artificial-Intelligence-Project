from models import rule, predicate
from theorems.theorem import Case, Theorem


def de_morgan_rules() -> list:
    return [
        # Reguli pentru reuniune
        rule("U1", ["In(?x, A)"], "In(?x, AuB)"),
        rule("U2", ["In(?x, B)"], "In(?x, AuB)"),
        rule("U3", ["Out(?x, A)", "Out(?x, B)"], "Out(?x, AuB)"),
        rule("U4", ["Out(?x, AuB)"], "Out(?x, A)"),
        rule("U5", ["Out(?x, AuB)"], "Out(?x, B)"),
        # Reguli pentru complement
        rule("C1", ["Out(?x, A)"], "In(?x, cA)"),
        rule("C2", ["In(?x, cA)"], "Out(?x, A)"),
        rule("C3", ["Out(?x, B)"], "In(?x, cB)"),
        rule("C4", ["In(?x, cB)"], "Out(?x, B)"),
        rule("C5", ["Out(?x, AuB)"], "In(?x, cAuB)"),
        rule("C6", ["In(?x, cAuB)"], "Out(?x, AuB)"),
        # Reguli pentru intersectie
        rule("I1", ["In(?x, cA)", "In(?x, cB)"], "In(?x, I)"),
        rule("I2", ["In(?x, I)"], "In(?x, cA)"),
        rule("I3", ["In(?x, I)"], "In(?x, cB)"),
    ]


def de_morgan() -> Theorem:
    cases = [
        Case(
            label="Incluziunea <= : c(A U B) <= c(A) ^ c(B)",
            facts=[predicate("In(c, cAuB)")],
            goal=predicate("In(c, I)"),
            note="c este un element arbitrar al lui c(A U B)",
        ),
        Case(
            label="Incluziunea >= : c(A) ^ c(B) <= c(A U B)",
            facts=[predicate("In(c, I)")],
            goal=predicate("In(c, cAuB)"),
            note="c este un element arbitrar al lui c(A) ^ c(B)",
        ),
    ]
    return Theorem(
        name="De Morgan",
        statement="c(A U B) = c(A) ^ c(B)",
        rules=de_morgan_rules(),
        cases=cases,
    )


def de_morgan_negative() -> Theorem:
    cases = [
        Case(
            label="Test negativ: A <= c(A U B) (trebuie sa esueze)",
            facts=[predicate("In(c, A)")],
            goal=predicate("In(c, cAuB)"),
            note="Afirmatie falsa: c in A nu implica c in c(A U B)",
        ),
    ]
    return Theorem(
        name="De Morgan (test negativ)",
        statement="A <= c(A U B)",
        rules=de_morgan_rules(),
        cases=cases,
    )