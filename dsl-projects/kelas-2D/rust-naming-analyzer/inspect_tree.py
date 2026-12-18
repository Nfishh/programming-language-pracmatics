
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from rust_naming_analyzer.rust_parser import RustSourceParser


def get_name(node):
    """Mengambil nama identifier dari node."""
    name_node = node.child_by_field_name("name")

    if name_node is not None:
        return name_node.text.decode("utf-8")

    return None


def print_tree(node, depth=0):
    """
    Menampilkan struktur identifier Rust secara hierarkis.
    Node yang tidak relevan dilewati, tetapi anaknya tetap diperiksa.
    """

    node_type = node.type
    label = None
    name = None

    # Deklarasi utama
    declarations = {
        "struct_item": "STRUCT",
        "enum_item": "ENUM",
        "trait_item": "TRAIT",
        "mod_item": "MODULE",
        "function_item": "FUNCTION",
        "function_signature_item": "METHOD",
        "const_item": "CONSTANT",
        "static_item": "STATIC",
        "impl_item": "IMPL",
    }

    if node_type in declarations:
        label = declarations[node_type]
        name = get_name(node)

        # Method dalam impl atau trait
        if node_type == "function_item":
            parent = node.parent
            if parent and parent.type in {"impl_item", "trait_item"}:
                label = "METHOD"

    elif node_type == "enum_variant":
        label = "ENUM VARIANT"
        name = get_name(node)

    elif node_type == "field_declaration":
        label = "FIELD"
        name_node = node.child_by_field_name("name")
        if name_node:
            name = name_node.text.decode("utf-8")

    elif node_type == "let_declaration":
        label = "VARIABLE"
        pattern = node.child_by_field_name("pattern")

        if pattern:
            names = []

            def extract_bindings(n):
                if n.type == "identifier":
                    names.append(n.text.decode("utf-8"))

                for child in n.children:
                    extract_bindings(child)

            extract_bindings(pattern)

            for variable in names:
                print(
                    "    " * depth
                    + f"{label} : {variable} "
                    + f"(line {node.start_point[0] + 1})"
                )

            # Hindari mencetak identifier pattern dua kali.
            for child in node.children:
                if child != pattern:
                    print_tree(child, depth)

            return

    # Cetak node yang dikenali
    if label and name:
        print(
            "    " * depth
            + f"{label} : {name} "
            + f"(line {node.start_point[0] + 1})"
        )
        depth += 1

    # Lanjutkan ke anak-anak AST
    for child in node.children:
        print_tree(child, depth)


def main():
    if len(sys.argv) < 2:
        print("Penggunaan: python inspect.py <file.rs>")
        return

    path = Path(sys.argv[1])

    if not path.exists():
        print(f"File tidak ditemukan: {path}")
        return

    try:
        parser = RustSourceParser()
        tree = parser.parse_tree(path.read_bytes())

        print("=" * 60)
        print("RUST IDENTIFIER HIERARCHY")
        print("=" * 60)

        print_tree(tree.root_node)

        print("=" * 60)

    except Exception as exc:
        print(f"[TREE-SITTER ERROR] {exc}")


if __name__ == "__main__":
    main()
