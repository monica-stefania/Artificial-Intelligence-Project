from __future__ import annotations
from dataclasses import dataclass
from models import Predicate, Rule 
from logic import unify, subst

@dataclass
class Step:
    round_no: int
    rule: Rule         
    theta: dict
    premises: list      
    conclusion: Predicate


def find_substitutions(premises: tuple, kb: set, theta: dict) -> list:
    if len(premises) == 0:
        return [theta]
    first = premises[0]
    rest = premises[1:]
    results = []
    for fact in kb:
        new_theta = unify(first, fact, theta)
        if new_theta is not None:
            results.extend(find_substitutions(rest, kb, new_theta))
    return results


def forward_chain(rules: list, facts: list, goal: Predicate):
    kb = set(facts)
    trace = []

    for fact in kb:
        if unify(fact, goal) is not None:
            return kb, trace, True

    counter = 0
    round_no = 0
    while True:
        round_no += 1
        new_facts = []
        for original in rules:
            counter += 1
            rule = original.standardize(counter)
            for theta in find_substitutions(rule.premises, kb, {}):
                q = subst(rule.conclusion, theta)
                if q in kb or q in new_facts:
                    continue
                new_facts.append(q)
                premises = [subst(p, theta) for p in rule.premises]
                trace.append(Step(round_no, original, theta, premises, q))
                if unify(q, goal) is not None:
                    kb.update(new_facts)
                    return kb, trace, True
        if len(new_facts) == 0:
            return kb, trace, False
        kb.update(new_facts)


def format_step(i: int, s: Step) -> str:
    parts = []
    for var, term in s.theta.items():
        parts.append(var.name.rsplit("_", 1)[0] + "/" + str(term))
    theta_str = "{" + ", ".join(parts) + "}"
    prem = " & ".join(str(p) for p in s.premises)
    return f"{i:>2}. (runda {s.round_no}) [{s.rule.name}] theta={theta_str}:  {prem}  =>  {s.conclusion}"


def print_trace(trace: list) -> None:
    for i, s in enumerate(trace, start=1):
        print("  " + format_step(i, s))
