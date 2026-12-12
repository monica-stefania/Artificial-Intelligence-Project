from __future__ import annotations
from dataclasses import dataclass

class Term:
    pass

@dataclass(frozen=True)
class Variable(Term):
    name: str

    def __str__(self) -> str:
        return "?" + self.name

@dataclass(frozen=True)
class Constant(Term):
    name: str

    def __str__(self) -> str:
        return self.name

@dataclass(frozen=True)
class Predicate:
    name: str
    args: tuple

    def __str__(self) -> str:
        args_str = ", ".join(str(a) for a in self.args)
        return f"{self.name}({args_str})"

@dataclass(frozen=True)
class Rule:
    name: str
    premises: tuple
    conclusion: Predicate

    def rename_predicate(self, p: Predicate, mapping: dict, counter: int) -> Predicate:
        new_args = []
        for arg in p.args:
            if isinstance(arg, Variable):
                if arg not in mapping:
                    mapping[arg] = Variable(f"{arg.name}_{counter}")
                new_args.append(mapping[arg])
            else:
                new_args.append(arg)
        return Predicate(p.name, tuple(new_args))

    def standardize(self, counter: int) -> Rule:
        mapping = {}
        new_premises = tuple(self.rename_predicate(p, mapping, counter) for p in self.premises)
        new_conclusion = self.rename_predicate(self.conclusion, mapping, counter)
        return Rule(self.name, new_premises, new_conclusion)

    def __str__(self) -> str:
        left = " & ".join(str(p) for p in self.premises)
        return f"{self.name}: {left} => {self.conclusion}"


def predicate(text: str) -> Predicate:
    name, rest = text.strip().split("(", 1)
    names = [a.strip() for a in rest.rstrip(")").split(",") if a.strip()]
    args = tuple(Variable(n[1:]) if n.startswith("?") else Constant(n) for n in names)
    return Predicate(name.strip(), args)


def rule(name: str, premises: list, conclusion: str) -> Rule:
    return Rule(name, tuple(predicate(p) for p in premises), predicate(conclusion))