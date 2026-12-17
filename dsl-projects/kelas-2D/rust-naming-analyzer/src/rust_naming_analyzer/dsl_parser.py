from dataclasses import dataclass
from pathlib import Path
from lark import Lark, Tree

@dataclass(frozen=True)
class RuleSpec:
    kind: str
    style: str

@dataclass(frozen=True)
class AnalyzerConfig:
    name: str
    target: str | None
    rules: tuple[RuleSpec, ...]

class DSLParseError(ValueError):
    pass

class DSLParser:
    def __init__(self, grammar_path: str | Path):
        self.parser = Lark.open(str(grammar_path), parser="lalr", start="start")

    def parse(self, source: str) -> AnalyzerConfig:
        try:
            tree = self.parser.parse(source)
        except Exception as exc:
            raise DSLParseError(str(exc)) from exc
        analyzer = tree.children[0]
        name = str(analyzer.children[0])
        target = None
        rules: list[RuleSpec] = []
        for statement in analyzer.children[1:]:
            if not isinstance(statement, Tree):
                continue
            if statement.data == "target_stmt":
                target = str(statement.children[0])[1:-1]
                # Decode escaped characters in the quoted DSL string.
                import json
                target = json.loads(str(statement.children[0]))
            elif statement.data == "rule_stmt":
                rules.append(RuleSpec(str(statement.children[0]), str(statement.children[1])))
        return AnalyzerConfig(name=name, target=target, rules=tuple(rules))
