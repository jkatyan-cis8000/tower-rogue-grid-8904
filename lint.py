#!/usr/bin/env python3
"""
Linter for the Tower Rogue Grid game.
Enforces layer architecture and file constraints.
"""

import ast
import sys
from pathlib import Path


# Layer order for dependency checking
LAYER_ORDER = ["utils", "providers", "types", "config", "repo", "service", "runtime", "ui"]

# Valid import patterns per layer
VALID_IMPORTS = {
    "utils": ["utils"],
    "providers": ["utils", "providers", "types", "config"],
    "types": ["types"],
    "config": ["types", "config"],
    "repo": ["types", "config", "repo"],
    "service": ["types", "config", "repo", "providers", "service"],
    "runtime": ["types", "config", "repo", "service", "providers", "runtime"],
    "ui": ["types", "config", "service", "runtime", "providers", "ui"],
}


def get_layer(filepath: Path) -> str | None:
    """Get the layer name for a file under src/."""
    src_dir = Path("src")
    try:
        relative = filepath.relative_to(src_dir)
        parts = relative.parts
        if parts:
            return parts[0]
    except ValueError:
        pass
    return None


def get_imports(filepath: Path) -> list[str]:
    """Get all import statements from a Python file."""
    imports = []
    try:
        with open(filepath) as f:
            tree = ast.parse(f.read(), filename=str(filepath))
    except (SyntaxError, UnicodeDecodeError):
        return imports
    
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                imports.append(node.module.split(".")[0])
    
    return imports


def check_line_count(filepath: Path) -> list[tuple[int, str]]:
    """Check if file exceeds 300 lines."""
    errors = []
    try:
        with open(filepath) as f:
            lines = f.readlines()
        if len(lines) > 300:
            errors.append((0, f"File exceeds 300 lines ({len(lines)} lines)"))
    except Exception:
        pass
    return errors


def check_layer_imports(filepath: Path) -> list[tuple[int, str]]:
    """Check that imports respect layer dependencies."""
    errors = []
    layer = get_layer(filepath)
    if layer is None:
        return errors
    
    valid = VALID_IMPORTS.get(layer, [])
    imports = get_imports(filepath)
    
    for imp in imports:
        # Allow standard library and third-party imports
        if imp in ["sys", "os", "json", "random", "curses", "typing", "enum", "collections"]:
            continue
        # Check if import is from a valid layer
        if imp not in valid:
            errors.append((0, f"Import '{imp}' not allowed from layer '{layer}'. Valid layers: {valid}"))
    
    return errors


def check_file_structure(filepath: Path) -> list[tuple[int, str]]:
    """Check that file is in a valid layer directory."""
    errors = []
    
    # Check file is under src/
    if not str(filepath).startswith("src/"):
        errors.append((0, "File must be under src/ directory"))
        return errors
    
    # Check file is in a known layer
    layer = get_layer(filepath)
    if layer is None:
        errors.append((0, f"File not in known layer directory. Valid layers: {LAYER_ORDER}"))
        return errors
    
    # Check layer directory exists
    layer_path = Path("src") / layer
    if not layer_path.exists():
        errors.append((0, f"Layer directory 'src/{layer}/' does not exist"))
    
    return errors


def lint_file(filepath: Path) -> list[tuple[int, str]]:
    """Lint a single file and return list of (line, message) errors."""
    errors = []
    errors.extend(check_file_structure(filepath))
    errors.extend(check_line_count(filepath))
    errors.extend(check_layer_imports(filepath))
    return errors


def main() -> int:
    """Run linter on all Python files and return exit code."""
    errors_by_file: dict[str, list[tuple[int, str]]] = {}
    
    # Find all Python files
    for filepath in Path(".").rglob("*.py"):
        # Skip hidden files and .state directories
        if any(part.startswith(".") for part in filepath.parts):
            continue
        if ".state" in filepath.parts:
            continue
        # Skip lint.py itself
        if filepath.name == "lint.py":
            continue
        
        errors = lint_file(filepath)
        if errors:
            errors_by_file[str(filepath)] = errors
    
    # Report errors
    if errors_by_file:
        print("Lint errors found:\n")
        for filepath, errors in sorted(errors_by_file.items()):
            print(f"{filepath}:")
            for line, message in errors:
                print(f"  Line {line}: {message}")
            print()
        return 1
    
    print("All files pass lint checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
