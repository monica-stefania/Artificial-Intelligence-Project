from theorems.theorem import Case, Theorem
from theorems.demorgan import de_morgan, de_morgan_negative
from theorems.distributivity import distributivity_direct, distributivity_inverse, distributivity_negative

def get_all_theorems() -> list:
    return [
        de_morgan(),
        de_morgan_negative(),
        distributivity_direct(),
        distributivity_inverse(),
        distributivity_negative()
    ]