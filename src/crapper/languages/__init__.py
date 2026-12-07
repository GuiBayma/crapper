"""Per-language function extraction."""

from crapper.languages import clojure, golang, java, python, rust, typescript
from crapper.model import Function

_READERS = {
    "clojure": (clojure.functions_in_source, ()),
    "java": (java.functions_in_source, (java.GRAMMAR,)),
    "go": (golang.functions_in_source, (golang.GRAMMAR,)),
    "typescript": (typescript.functions_in_source, typescript.GRAMMARS),
    "python": (python.functions_in_source, (python.GRAMMAR,)),
    "rust": (rust.functions_in_source, (rust.GRAMMAR,)),
}


def required_tree_sitter_grammars() -> tuple[str, ...]:
    """Lista em ordem alfabética as gramáticas exigidas, sem carregar parsers."""
    required = {grammar for _, grammars in _READERS.values() for grammar in grammars}
    return tuple(sorted(required))


def functions_in_file(
    language: str, source: str, path: str, project_root: str
) -> list[Function]:
    entry = _READERS.get(language)
    if entry is None:
        return []
    reader, _ = entry
    return reader(source, path, project_root)
