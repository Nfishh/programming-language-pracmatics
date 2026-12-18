import argparse
import glob
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from rust_naming_analyzer.dsl_parser import DSLParser, DSLParseError
from rust_naming_analyzer.semantic import SemanticValidator
from rust_naming_analyzer.rust_parser import RustSourceParser
from rust_naming_analyzer.naming_checker import NamingChecker
from rust_naming_analyzer.reporter import format_report

def main():
    cli = argparse.ArgumentParser(description="Validasi aturan penamaan pada source code Rust.")
    cli.add_argument("config", help="Path file konfigurasi .rna")
    cli.add_argument("--strict", action="store_true", help="Wajibkan seluruh 10 kategori rule.")
    args = cli.parse_args()
    config_path = Path(args.config).resolve()
    try:
        config = DSLParser(ROOT / "grammar.lark").parse(config_path.read_text(encoding="utf-8"))
    except (OSError, DSLParseError) as exc:
        print(f"[DSL ERROR] {exc}", file=sys.stderr); return 2
    diagnostics = SemanticValidator().validate(config, strict=args.strict)
    if diagnostics:
        for d in diagnostics: print(f"[{d.code}] {d.message}", file=sys.stderr)
        return 2
    target_pattern = str((config_path.parent / config.target).resolve())
    files = sorted(Path(p) for p in glob.glob(target_pattern, recursive=True) if Path(p).is_file() and p.endswith(".rs"))
    if not files:
        print(f"[TARGET ERROR] Tidak ditemukan file Rust untuk target: {config.target}", file=sys.stderr); return 2
    try:
        rust_parser = RustSourceParser()
        checker = NamingChecker()
        
        has_issues = False

        for path in files:
            identifiers = rust_parser.parse_file(path)
            
            # Analisis hanya untuk file yang sedang diproses
            issues = checker.check(identifiers, config)
            

            print("\n" + "=" * 65)
            print(f"FILE: {path.relative_to(ROOT)}")
            print("=" * 65)

            # Cetak laporan file ini saja
            print(
                format_report(
                    config.name,
                    1,
                    len(identifiers),
                    issues
                )
            )

            if issues:
                has_issues = True

        return 1 if has_issues else 0
    except (RuntimeError, ValueError, OSError) as exc:
        print(f"[ANALYSIS ERROR] {exc}", file=sys.stderr); return 2

if __name__ == "__main__":
    raise SystemExit(main())
