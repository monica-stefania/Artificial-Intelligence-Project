from __future__ import annotations
from models import Variable, Constant, Predicate, Term


def walk(term, theta: dict):
    while isinstance(term, Variable) and term in theta:
        term = theta[term]
    return term


def subst(pred: Predicate, theta: dict) -> Predicate:
    new_args = tuple(walk(a, theta) for a in pred.args)
    return Predicate(pred.name, new_args)


def occur_check(var: Variable, x, theta: dict) -> bool:
    if var == x:
        return True
    if isinstance(x, Variable) and x in theta:
        return occur_check(var, theta[x], theta)
    if isinstance(x, Predicate):
        return occur_check(var, x.args, theta)
    if isinstance(x, (tuple, list)):
        for element in x:
            if occur_check(var, element, theta):
                return True
    return False


def unify_var(var: Variable, x, theta: dict):
    if var in theta:
        return unify(theta[var], x, theta)
    if isinstance(x, Variable) and x in theta:
        return unify(var, theta[x], theta)
    if occur_check(var, x, theta):
        return None
    new_theta = dict(theta)
    new_theta[var] = x
    return new_theta


def unify(x, y, theta: dict = None):
    if theta is None:
        theta = {}
    if x == y:
        return theta
    if isinstance(x, Variable):
        return unify_var(x, y, theta)
    if isinstance(y, Variable):
        return unify_var(y, x, theta)
    if isinstance(x, Predicate) and isinstance(y, Predicate):
        theta_op = unify(x.name, y.name, theta)
        if theta_op is None:
            return None
        return unify(x.args, y.args, theta_op)
    if isinstance(x, (tuple, list)) and isinstance(y, (tuple, list)):
        if len(x) == 0 or len(y) == 0:
            return None
        theta_first = unify(x[0], y[0], theta)
        if theta_first is None:
            return None
        return unify(x[1:], y[1:], theta_first)
    return None


def format_subst(theta: dict) -> str:
    if not theta:
        return "{}"
    parts = [f"{v.name}/{t}" for v, t in theta.items()]
    return "{" + ", ".join(parts) + "}"