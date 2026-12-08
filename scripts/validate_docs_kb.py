#!/usr/bin/env python3
"""Read-only structural check for docs/, INDEX.md, and graph.json."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote


INDEX_DOC_PATH = re.compile(r"docs/[^\s)<>\"'`]+\.md")


def _safe_doc_path(value: str, docs_root: Path) -> Path | None:
    """Resolve a repo-relative docs path without allowing it outside docs/."""
    rel = PurePosixPath(unquote(value.removeprefix("docs/")))
    if rel.is_absolute() or ".." in rel.parts:
        return None
    candidate = docs_root.joinpath(*rel.parts)
    try:
        candidate.resolve().relative_to(docs_root.resolve())
    except ValueError:
        return None
    return candidate


def validate(root: Path) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    docs_root = root / "docs"
    index_path = root / "INDEX.md"
    graph_path = root / "graph.json"

    if not docs_root.is_dir():
        errors.append(f"missing docs directory: {docs_root}")
        source_paths: set[str] = set()
    else:
        source_paths = {
            path.relative_to(docs_root).as_posix()
            for path in docs_root.rglob("*.md")
            if path.is_file()
        }

    if not graph_path.is_file():
        errors.append(f"missing graph file: {graph_path}")
        graph: dict = {}
    else:
        try:
            graph = json.loads(graph_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"cannot read graph.json: {exc}")
            graph = {}

    if not isinstance(graph, dict):
        errors.append("graph.json root must be an object")
        graph = {}

    raw_nodes = graph.get("nodes", [])
    raw_edges = graph.get("edges", [])
    summary = graph.get("summary", {})
    nodes = raw_nodes if isinstance(raw_nodes, list) else []
    edges = raw_edges if isinstance(raw_edges, list) else []
    if not isinstance(raw_nodes, list):
        errors.append("graph.json nodes must be an array")
    if not isinstance(raw_edges, list):
        errors.append("graph.json edges must be an array")
    if not isinstance(summary, dict):
        errors.append("graph.json summary must be an object")
        summary = {}

    node_paths: set[str] = set()
    duplicate_paths: set[str] = set()
    zero_text_nodes = 0
    for index, node in enumerate(nodes):
        if not isinstance(node, dict):
            errors.append(f"graph node #{index} must be an object")
            continue
        path = node.get("path")
        if not isinstance(path, str) or not path:
            errors.append(f"graph node #{index} has no non-empty path")
            continue
        normalized = PurePosixPath(path).as_posix()
        if normalized != path or path.startswith("/") or ".." in PurePosixPath(path).parts:
            errors.append(f"invalid graph node path: {path}")
            continue
        if path in node_paths:
            duplicate_paths.add(path)
        node_paths.add(path)
        if node.get("chars_text") == 0:
            zero_text_nodes += 1

    for path in sorted(duplicate_paths):
        errors.append(f"duplicate graph node path: {path}")

    incoming: set[str] = set()
    outgoing: set[str] = set()
    for index, edge in enumerate(edges):
        if not isinstance(edge, dict):
            errors.append(f"graph edge #{index} must be an object")
            continue
        source = edge.get("source")
        target = edge.get("target")
        if not isinstance(source, str) or not isinstance(target, str):
            errors.append(f"graph edge #{index} must have string source and target endpoints")
            continue
        if source not in node_paths:
            errors.append(f"dangling graph edge source: {source}")
        if target not in node_paths:
            errors.append(f"dangling graph edge target: {target}")
        outgoing.add(source)
        incoming.add(target)

    isolated_nodes = sum(
        1 for path in node_paths if path not in incoming and path not in outgoing
    )

    graph_only = sorted(node_paths - source_paths)
    source_only = sorted(source_paths - node_paths)
    for path in graph_only:
        errors.append(f"graph node has no docs source: docs/{path}")
    for path in source_only:
        errors.append(f"docs source has no graph node: docs/{path}")

    if not index_path.is_file():
        errors.append(f"missing index file: {index_path}")
        index_text = ""
    else:
        try:
            index_text = index_path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"cannot read INDEX.md: {exc}")
            index_text = ""

    indexed_paths = set(INDEX_DOC_PATH.findall(index_text))
    for index_path_value in sorted(indexed_paths):
        source = _safe_doc_path(index_path_value, docs_root)
        if source is None:
            errors.append(f"unsafe INDEX.md docs path: {index_path_value}")
        elif not source.is_file():
            errors.append(f"INDEX.md path has no source file: {index_path_value}")

    observed = {
        "nodes": len(nodes),
        "edges": len(edges),
        "isolated_nodes": isolated_nodes,
    }
    for key, actual in observed.items():
        declared = summary.get(key)
        if not isinstance(declared, int) or isinstance(declared, bool):
            errors.append(f"graph.json summary.{key} must be an integer (observed {actual})")
        elif declared != actual:
            errors.append(
                f"graph.json summary.{key} is {declared}, observed {actual}"
            )

    metrics = {
        "pages": len(source_paths),
        "nodes": len(nodes),
        "edges": len(edges),
        "zero_text_nodes": zero_text_nodes,
        "isolated_nodes": isolated_nodes,
        "indexed_paths": len(indexed_paths),
    }
    return errors, metrics


def main() -> int:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Validate docs/, INDEX.md, and graph.json without modifying them."
    )
    parser.add_argument(
        "root",
        nargs="?",
        type=Path,
        default=default_root,
        help=f"repository root (default: {default_root})",
    )
    args = parser.parse_args()
    root = args.root.resolve()

    errors, metrics = validate(root)
    print(
        "Corpus metrics: "
        f"pages={metrics['pages']} nodes={metrics['nodes']} "
        f"edges={metrics['edges']} index_paths={metrics['indexed_paths']}"
    )
    print(
        "Coverage metrics (not structural failures): "
        f"chars_text_zero={metrics['zero_text_nodes']} "
        f"isolated_nodes={metrics['isolated_nodes']}"
    )
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        print(f"Validation failed with {len(errors)} structural error(s).", file=sys.stderr)
        return 1
    print("Validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
