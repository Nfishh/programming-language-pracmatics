from dataclasses import dataclass
from .dsl_parser import AnalyzerConfig

DEFAULT_STYLES = {
    "struct": "upper_camel", "enum": "upper_camel",
    "enum_variant": "upper_camel", "trait": "upper_camel",
    "function": "snake_case", "method": "snake_case",
    "module": "snake_case", "variable": "snake_case",
    "constant": "screaming_snake_case", "static": "screaming_snake_case",
}

@dataclass(frozen=True)
class Diagnostic:
    code: str
    message: str

class SemanticValidator:
    def validate(self, config: AnalyzerConfig, strict: bool = False) -> list[Diagnostic]:
        diagnostics: list[Diagnostic] = []
        if not config.target:
            diagnostics.append(Diagnostic("RNA001", "Deklarasi target wajib tersedia."))
        seen: set[str] = set()
        for rule in config.rules:
            if rule.kind in seen:
                diagnostics.append(Diagnostic("RNA002", f"Rule '{rule.kind}' dideklarasikan lebih dari sekali."))
                continue
            seen.add(rule.kind)
            expected = DEFAULT_STYLES.get(rule.kind)
            if expected and rule.style != expected:
                diagnostics.append(Diagnostic("RNA003", f"Style '{rule.style}' untuk '{rule.kind}' tidak sesuai; gunakan '{expected}'."))
        if strict:
            missing = sorted(set(DEFAULT_STYLES) - seen)
            if missing:
                diagnostics.append(Diagnostic("RNA004", "Rule wajib belum didefinisikan: " + ", ".join(missing) + "."))
        return diagnostics
