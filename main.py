from models import rule, predicate
from theorems.demorgan import de_morgan
from theorems.theorem import Case, Theorem
from proof import prove_theorem

if __name__ == "__main__":
    # rules = [
    #     rule("C6", ["In(?x, cAuB)"], "Out(?x, AuB)"),
    #     rule("U4", ["Out(?x, AuB)"], "Out(?x, A)"),
    # ]
    # cases = [
    #     Case("Test rapid", [predicate("In(c, cAuB)")], predicate("Out(c, A)")),
    # ]
    # test_th = Theorem("Test simplu", "c(A U B) => Out(A)", rules, cases)

    lines, ok = prove_theorem(de_morgan())
    print("\n".join(lines))