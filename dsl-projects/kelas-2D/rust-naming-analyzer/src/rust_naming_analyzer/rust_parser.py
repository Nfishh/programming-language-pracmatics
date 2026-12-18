from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Identifier:
    name: str
    kind: str
    line: int

class RustParseError(ValueError):
    pass

class RustSourceParser:
    """Extract supported Rust declarations using Tree-sitter (not regex parsing)."""
    def __init__(self):
        try:
            import tree_sitter
            import tree_sitter_rust
            language = tree_sitter.Language(tree_sitter_rust.language())
            try:
                self.parser = tree_sitter.Parser(language)
            except TypeError:  # Compatibility with Tree-sitter 0.23+ API variants.
                self.parser = tree_sitter.Parser()
                self.parser.language = language
        except ImportError as exc:
            raise RuntimeError("Dependensi Tree-sitter belum tersedia. Jalankan: pip install -r requirements.txt") from exc

    def parse_tree(self, source: bytes):
        """Menghasilkan AST Tree-sitter tanpa ekstraksi identifier."""
        tree = self.parser.parse(source)

        if tree.root_node.has_error:
            raise RustParseError(
                "Source Rust mengandung syntax error Tree-sitter."
            )

        return tree

    def parse_file(self, path: str | Path) -> list[Identifier]:
        path = Path(path)
        return self.parse(path.read_bytes())

    def parse(self, source: bytes) -> list[Identifier]:
        tree = self.parse_tree(source)
        found: list[Identifier] = []
        def walk(node, ancestors):
            t = node.type
            parent_types = [a.type for a in ancestors]
            if t in {"struct_item", "enum_item", "trait_item", "mod_item", "const_item", "static_item", "function_item", "function_signature_item"}:
                name_node = node.child_by_field_name("name")
                if name_node is not None:
                    kind = {"struct_item":"struct", "enum_item":"enum", "trait_item":"trait", "mod_item":"module", "const_item":"constant", "static_item":"static"}.get(t)
                    if t in {"function_item", "function_signature_item"}:
                        kind = "method" if any(x in {"impl_item", "trait_item"} for x in parent_types) else "function"
                    found.append(Identifier(name_node.text.decode("utf-8"), kind, name_node.start_point[0] + 1))
            elif t == "enum_variant":
                name_node = node.child_by_field_name("name")
                if name_node is None and node.child_count:
                    name_node = node.child(0)
                if name_node is not None:
                    found.append(Identifier(name_node.text.decode("utf-8"), "enum_variant", name_node.start_point[0] + 1))
            elif t == "let_declaration":
                pattern = node.child_by_field_name("pattern")
                if pattern is not None:
                    def bindings(n):
                        if n.type in {"identifier", "shorthand_field_identifier"}:
                            value = n.text.decode("utf-8")
                            if value != "_":
                                found.append(Identifier(value, "variable", n.start_point[0] + 1))
                        for child in n.children:
                            bindings(child)
                    bindings(pattern)
            for child in node.children:
                walk(child, ancestors + [node])
        walk(tree.root_node, [])
        # De-duplicate exact nodes in case a grammar pattern exposes the same binding twice.
        unique = {(x.name, x.kind, x.line): x for x in found}
        return list(unique.values())
