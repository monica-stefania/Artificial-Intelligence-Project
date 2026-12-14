from theorems.theorem import Theorem
from forward_chaining import forward_chain, format_step


def prove_theorem(theorem: Theorem):
    lines = []
    lines.append("TEOREMA: " + theorem.name)
    lines.append("Enunt: " + theorem.statement)
    lines.append("")
    lines.append("Reguli:")
    for r in theorem.rules:
        lines.append("  " + str(r))

    all_ok = True
    for case in theorem.cases:
        lines.append("")
        lines.append("-" * 70)
        lines.append(case.label)
        if case.note:
            lines.append("  (" + case.note + ")")
        lines.append("  Fapte initiale: " + ", ".join(str(f) for f in case.facts))
        lines.append("  Tinta: " + str(case.goal))
        kb, trace, found = forward_chain(theorem.rules, case.facts, case.goal)
        for i, step in enumerate(trace, start=1):
            lines.append("  " + format_step(i, step))
        if found and not trace:
            lines.append(" (Tinta se afla deja in faptele initiale)")
        lines.append("  => " + ("DEMONSTRAT" if found else "NEDEMONSTRAT"))
        all_ok = all_ok and found

    lines.append("")
    lines.append("=" * 70)
    lines.append("Concluzie: teorema '" + theorem.name + "' este "
                 + ("DEMONSTRATA" if all_ok else "NEDEMONSTRATA"))
    return lines, all_ok
