from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from rust_naming_analyzer.dsl_parser import DSLParser
from rust_naming_analyzer.semantic import SemanticValidator

parser = DSLParser(ROOT / "grammar.lark")

def load(rel): return (ROOT / rel).read_text(encoding="utf-8")

def test_minimal_config_is_valid_in_normal_mode():
    cfg = parser.parse(load("test_cases/valid/minimal.rna"))
    assert SemanticValidator().validate(cfg) == []

def test_complete_default_config_is_valid_in_strict_mode():
    cfg = parser.parse(load("test_cases/valid/default_rules.rna"))
    assert SemanticValidator().validate(cfg, strict=True) == []

def test_duplicate_rule_is_semantic_error():
    cfg = parser.parse(load("test_cases/invalid/semantic/duplicate_rule.rna"))
    assert any(d.code == "RNA002" for d in SemanticValidator().validate(cfg))

def test_style_mismatch_is_semantic_error():
    cfg = parser.parse(load("test_cases/invalid/semantic/style_mismatch.rna"))
    assert any(d.code == "RNA003" for d in SemanticValidator().validate(cfg))

def test_missing_target_is_semantic_error():
    cfg = parser.parse("analyzer NoTarget { rule function: snake_case }")
    assert any(d.code == "RNA001" for d in SemanticValidator().validate(cfg))

def test_strict_mode_reports_missing_categories():
    cfg = parser.parse(load("test_cases/valid/minimal.rna"))
    assert any(d.code == "RNA004" for d in SemanticValidator().validate(cfg, strict=True))


def test_naming_patterns():
    from rust_naming_analyzer.naming_checker import PATTERNS
    assert PATTERNS["upper_camel"].fullmatch("UserAccount")
    assert PATTERNS["snake_case"].fullmatch("calculate_total")
    assert PATTERNS["screaming_snake_case"].fullmatch("MAX_SIZE")
    assert not PATTERNS["snake_case"].fullmatch("CalculateTotal")
