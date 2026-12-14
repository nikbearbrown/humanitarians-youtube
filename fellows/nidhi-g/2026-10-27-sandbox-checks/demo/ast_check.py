"""Static (AST) check for an AI-written habit function, as in Myelin's planned "AST sanitizer".

Parses the source WITHOUT running it and rejects banned imports and banned calls.
Illustrative lists: the spec says "bans network, disk I/O, dangerous modules" without naming them.
"""
import ast
import sys

BANNED_MODULES = {"socket", "requests", "urllib", "http", "subprocess", "os", "shutil"}
BANNED_CALLS = {"open", "eval", "exec", "compile", "__import__"}


def check(source):
    problems = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""]
        else:
            names = []
        for n in names:
            if n.split(".")[0] in BANNED_MODULES:
                problems.append(f"line {node.lineno}: import {n}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in BANNED_CALLS:
            problems.append(f"line {node.lineno}: call {node.func.id}()")
    return problems


if __name__ == "__main__":
    for path in sys.argv[1:]:
        problems = check(open(path, encoding="utf-8").read())
        print(f"{path.split('/')[-1]}: {'REJECT ' + '; '.join(problems) if problems else 'PASS'}")
