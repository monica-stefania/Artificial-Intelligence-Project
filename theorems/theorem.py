from dataclasses import dataclass, field
from models import Predicate 

@dataclass
class Case:
    label: str
    facts: list         
    goal: Predicate      
    note: str = ""


@dataclass
class Theorem:
    name: str
    statement: str
    rules: list
    cases: list = field(default_factory=list)
