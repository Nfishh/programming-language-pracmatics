import re
from dataclasses import dataclass
from .dsl_parser import AnalyzerConfig
from .rust_parser import Identifier

PATTERNS = {
    "upper_camel": re.compile(r"^[A-Z][A-Za-z0-9]*$"),
    "snake_case": re.compile(r"^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$"),
    "screaming_snake_case": re.compile(r"^[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)*$"),
}
@dataclass(frozen=True)
class NamingIssue:
    identifier: Identifier
    expected_style: str

class NamingChecker:
    def check(self, identifiers: list[Identifier], config: AnalyzerConfig) -> list[NamingIssue]:
        styles = {rule.kind: rule.style for rule in config.rules}
        issues = []
        for identifier in identifiers:
            style = styles.get(identifier.kind)
            pattern = PATTERNS.get(style) if style else None
            if pattern and not pattern.fullmatch(identifier.name):
                issues.append(NamingIssue(identifier, style))
        return issues
