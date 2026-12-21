"""Turn a multi-file solution into the single block Cogniterra's code box wants.

The same flattened text is what the kit runs and what it hands the learner to
paste, so nothing can pass locally and then fail because a helper was left
behind.

Each language keeps its natural layout:

    python   lib/*.py       imported as `from lib.graphs import de_bruijn`
    java     lib/*.java     ordinary non-public classes
    go       lib/*.go       ordinary files in `package main`
    cpp      lib/*.h|*.cpp  ordinary headers, included as "graphs.h"
"""
from __future__ import annotations

import ast
import os
import re
from typing import Dict, List, Set, Tuple

JAVA_IMPORT_RE = re.compile(r"^\s*import\s+[^;]+;\s*$")
CPP_INCLUDE_SYSTEM_RE = re.compile(r"^\s*#\s*include\s+<[^>]+>\s*$")
CPP_INCLUDE_LOCAL_RE = re.compile(r"^\s*#\s*include\s+\"[^\"]+\"\s*$")
CPP_PRAGMA_ONCE_RE = re.compile(r"^\s*#\s*pragma\s+once\s*$")
GO_PACKAGE_RE = re.compile(r"^\s*package\s+\w+\s*$")
GO_IMPORT_SINGLE_RE = re.compile(r"^\s*import\s+\"[^\"]+\"\s*$")
GO_IMPORT_BLOCK_START_RE = re.compile(r"^\s*import\s*\(\s*$")
GO_IMPORT_BLOCK_END_RE = re.compile(r"^\s*\)\s*$")
GO_QUOTED_RE = re.compile(r"\"[^\"]+\"")

HASH_BANNER = "# ---- from %s ----"
SLASH_BANNER = "// ---- from %s ----"
LIB_NAME = "lib"


class FlattenError(Exception):
    """Raised when a learner's project cannot be turned into one block."""


def read(path: str) -> str:
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read()


def strip_matching(text: str, pattern: "re.Pattern[str]") -> Tuple[str, List[str]]:
    """Remove every line matching pattern, returning the rest and what was removed."""
    kept: List[str] = []
    taken: List[str] = []
    for line in text.splitlines():
        if pattern.match(line):
            taken.append(line.strip())
        else:
            kept.append(line)
    return ("\n".join(kept), taken)


def dedupe(items: List[str]) -> List[str]:
    seen: Set[str] = set()
    result: List[str] = []
    for item in items:
        if item in seen:
            continue
        seen.add(item)
        result.append(item)
    return result


def join_blocks(blocks: List[str]) -> str:
    kept: List[str] = []
    for block in blocks:
        if block.strip():
            kept.append(block)
    return "\n\n".join(kept) + "\n"


def lib_files(lib_dir: str, extensions: Tuple[str, ...]) -> List[str]:
    """Headers before sources, each group alphabetical, so C++ declarations land first."""
    if not os.path.isdir(lib_dir):
        return []
    headers: List[str] = []
    sources: List[str] = []
    for entry in sorted(os.listdir(lib_dir)):
        path = os.path.join(lib_dir, entry)
        if not os.path.isfile(path):
            continue
        for extension in extensions:
            if not entry.endswith(extension):
                continue
            if extension in (".h", ".hpp"):
                headers.append(path)
            else:
                sources.append(path)
            break
    return headers + sources


def label_for(path: str, project_root: str) -> str:
    if project_root and path.startswith(project_root):
        return path[len(project_root):].lstrip(os.sep)
    return os.path.basename(path)


# ---------------------------------------------------------------- python

def imported_lib_module(node: ast.stmt) -> str:
    """The lib module this import refers to, or '' when it imports something else."""
    if isinstance(node, ast.ImportFrom):
        if node.module is None:
            return ""
        parts = node.module.split(".")
        if parts[0] == LIB_NAME and len(parts) >= 2:
            return parts[1]
        return ""
    if isinstance(node, ast.Import):
        for alias in node.names:
            parts = alias.name.split(".")
            if parts[0] == LIB_NAME and len(parts) >= 2:
                return parts[1]
    return ""


def python_strip_imports(source: str) -> Tuple[str, List[str], List[str]]:
    """Return (source without imports, lib modules imported, other import lines)."""
    try:
        tree = ast.parse(source)
    except SyntaxError as error:
        raise FlattenError("could not parse the file: %s" % error)
    lines = source.splitlines()
    drop: Set[int] = set()
    modules: List[str] = []
    others: List[str] = []
    for node in tree.body:
        if not isinstance(node, (ast.Import, ast.ImportFrom)):
            continue
        last = getattr(node, "end_lineno", node.lineno)
        number = node.lineno
        while number <= last:
            drop.add(number)
            number = number + 1
        module = imported_lib_module(node)
        if module:
            modules.append(module)
            continue
        number = node.lineno
        while number <= last:
            others.append(lines[number - 1].strip())
            number = number + 1
    kept: List[str] = []
    for index, line in enumerate(lines, start=1):
        if index not in drop:
            kept.append(line)
    return ("\n".join(kept), modules, others)


def python_gather(module: str, lib_dir: str, order: List[str],
                  bodies: Dict[str, str], imports: List[str], stack: List[str]) -> None:
    """Depth-first so a module's own dependencies are emitted before it is."""
    if module in bodies:
        return
    if module in stack:
        raise FlattenError("circular import through %s/%s.py" % (LIB_NAME, module))
    path = os.path.join(lib_dir, module + ".py")
    if not os.path.exists(path):
        raise FlattenError("no such module: %s/%s.py" % (LIB_NAME, module))
    stack.append(module)
    body, dependencies, others = python_strip_imports(read(path))
    for dependency in dependencies:
        python_gather(dependency, lib_dir, order, bodies, imports, stack)
    stack.pop()
    imports.extend(others)
    bodies[module] = body
    order.append(module)


def flatten_python(solution_path: str, lib_dir: str, project_root: str) -> str:
    body, modules, imports = python_strip_imports(read(solution_path))
    order: List[str] = []
    bodies: Dict[str, str] = {}
    collected: List[str] = []
    for module in modules:
        python_gather(module, lib_dir, order, bodies, collected, [])
    imports = collected + imports
    blocks: List[str] = []
    if imports:
        blocks.append("\n".join(dedupe(imports)))
    for module in order:
        label = label_for(os.path.join(lib_dir, module + ".py"), project_root)
        blocks.append(HASH_BANNER % label + "\n" + bodies[module].strip("\n"))
    blocks.append(body.strip("\n"))
    return join_blocks(blocks)


# ------------------------------------------------------------------ java

def flatten_java(solution_path: str, lib_dir: str, project_root: str) -> str:
    bodies: List[str] = []
    imports: List[str] = []
    for path in lib_files(lib_dir, (".java",)):
        body, taken = strip_matching(read(path), JAVA_IMPORT_RE)
        imports.extend(taken)
        bodies.append(SLASH_BANNER % label_for(path, project_root) + "\n" + body.strip("\n"))
    body, taken = strip_matching(read(solution_path), JAVA_IMPORT_RE)
    imports.extend(taken)
    blocks: List[str] = []
    if imports:
        blocks.append("\n".join(dedupe(imports)))
    blocks.extend(bodies)
    blocks.append(body.strip("\n"))
    return join_blocks(blocks)


# -------------------------------------------------------------------- go

def go_strip_import_block(text: str) -> Tuple[str, List[str]]:
    kept: List[str] = []
    taken: List[str] = []
    inside = False
    for line in text.splitlines():
        if not inside and GO_IMPORT_BLOCK_START_RE.match(line):
            inside = True
            continue
        if inside and GO_IMPORT_BLOCK_END_RE.match(line):
            inside = False
            continue
        if inside:
            stripped = line.strip()
            if stripped:
                taken.append(stripped)
            continue
        kept.append(line)
    return ("\n".join(kept), taken)


def go_split(text: str) -> Tuple[str, List[str]]:
    body, _ = strip_matching(text, GO_PACKAGE_RE)
    body, block = go_strip_import_block(body)
    body, singles = strip_matching(body, GO_IMPORT_SINGLE_RE)
    imports: List[str] = []
    imports.extend(block)
    for line in singles:
        match = GO_QUOTED_RE.search(line)
        if match is not None:
            imports.append(match.group(0))
    return (body, imports)


def flatten_go(solution_path: str, lib_dir: str, project_root: str) -> str:
    bodies: List[str] = []
    imports: List[str] = []
    for path in lib_files(lib_dir, (".go",)):
        body, taken = go_split(read(path))
        imports.extend(taken)
        bodies.append(SLASH_BANNER % label_for(path, project_root) + "\n" + body.strip("\n"))
    body, taken = go_split(read(solution_path))
    imports.extend(taken)
    blocks: List[str] = ["package main"]
    merged = dedupe(imports)
    if merged:
        lines: List[str] = ["import ("]
        for entry in merged:
            lines.append("\t" + entry)
        lines.append(")")
        blocks.append("\n".join(lines))
    blocks.extend(bodies)
    blocks.append(body.strip("\n"))
    return join_blocks(blocks)


# ------------------------------------------------------------------- cpp

def cpp_split(text: str) -> Tuple[str, List[str]]:
    body, includes = strip_matching(text, CPP_INCLUDE_SYSTEM_RE)
    body, _ = strip_matching(body, CPP_INCLUDE_LOCAL_RE)
    body, _ = strip_matching(body, CPP_PRAGMA_ONCE_RE)
    return (body, includes)


def flatten_cpp(solution_path: str, lib_dir: str, project_root: str) -> str:
    bodies: List[str] = []
    includes: List[str] = []
    for path in lib_files(lib_dir, (".h", ".hpp", ".cpp")):
        body, taken = cpp_split(read(path))
        includes.extend(taken)
        bodies.append(SLASH_BANNER % label_for(path, project_root) + "\n" + body.strip("\n"))
    body, taken = cpp_split(read(solution_path))
    includes.extend(taken)
    blocks: List[str] = []
    if includes:
        blocks.append("\n".join(dedupe(includes)))
    blocks.extend(bodies)
    blocks.append(body.strip("\n"))
    return join_blocks(blocks)


def flatten(language: str, solution_path: str, project_root: str) -> str:
    lib_dir = os.path.join(project_root, LIB_NAME)
    if language == "python":
        return flatten_python(solution_path, lib_dir, project_root)
    if language == "java":
        return flatten_java(solution_path, lib_dir, project_root)
    if language == "go":
        return flatten_go(solution_path, lib_dir, project_root)
    if language == "cpp":
        return flatten_cpp(solution_path, lib_dir, project_root)
    raise FlattenError("unknown language: %s" % language)
