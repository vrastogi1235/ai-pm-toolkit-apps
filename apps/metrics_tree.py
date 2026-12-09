"""Check and print a metric tree. Every leaf needs an owner and a lever, otherwise it is a number nobody can move."""
import json
import sys


def problems(node, path=""):
    here = f"{path}/{node.get('name', '?')}"
    out = [] if node.get("name") else [f"{here}: missing name"]
    kids = node.get("children", [])
    if not kids:
        out += [f"{here}: leaf has no {k}" for k in ("owner", "lever") if not node.get(k)]
    for k in kids:
        out += problems(k, here)
    return out


def render(node, depth=0):
    tag = f" ({node['owner']}: {node['lever']})" if not node.get("children") else ""
    return "\n".join(["  " * depth + node["name"] + tag] + [render(k, depth + 1) for k in node.get("children", [])])


if __name__ == "__main__":
    tree = json.load(open(sys.argv[1]))
    print(render(tree))
    for p in problems(tree):
        print("PROBLEM", p)
