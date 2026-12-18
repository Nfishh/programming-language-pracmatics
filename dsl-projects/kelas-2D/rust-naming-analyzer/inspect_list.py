
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from rust_naming_analyzer.rust_parser import RustSourceParser

def main():

    def pretty_print_ast(node, depth=0):
        """Menampilkan AST dengan indentasi hierarkis."""

        indent = "    " * depth

        # Nama node
        node_name = node.type

        # Ambil teks identifier atau literal
        if node.child_count == 0:
            value = node.text.decode("utf-8", errors="replace")
            value = value.replace("\n", "\\n")

            # Batasi panjang teks
            if len(value) > 50:
                value = value[:47] + "..."

            print(f"{indent}└── {node_name}: {value}")
            return

        print(f"{indent}└── {node_name}")

        for child in node.children:
            pretty_print_ast(child, depth + 1)

    if len(sys.argv) < 2:
        print("Penggunaan: python inspect_tree.py <file.rs>")
        return

    path = Path(sys.argv[1])

    if not path.exists():
        print(f"File tidak ditemukan: {path}")
        return

    parser = RustSourceParser()

    try:
        source = path.read_bytes()

        # Tahap 1: Membentuk AST
        tree = parser.parse_tree(source)

        print("=" * 60)
        print("TREE-SITTER ABSTRACT SYNTAX TREE")
        print("=" * 60)
        pretty_print_ast(tree.root_node)

        # Tahap 2: Ekstraksi identifier
        identifiers = parser.parse(source)

        print("\n" + "=" * 60)
        print("HASIL EKSTRAKSI IDENTIFIER")
        print("=" * 60)

        for item in identifiers:
            print(
                f"Line {item.line:<3} "
                f"| {item.kind:<15} "
                f"| {item.name}"
            )

        print(f"\nTotal identifier: {len(identifiers)}")

    except Exception as exc:
        print(f"[TREE-SITTER ERROR] {exc}")

if __name__ == "__main__":
    main()
