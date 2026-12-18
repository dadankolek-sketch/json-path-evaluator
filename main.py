import json
import os


def walk(node, keys):
    for key in keys:
        if not isinstance(node, dict) or key not in node:
            return None
        node = node[key]
    return node


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(n for n in os.listdir(src) if n.endswith(".in"))
    with open(f"{src}/{name}", "rb") as fh:
        lines = fh.read().decode("utf-8").split("\n")  # "\n" only: U+2028 may sit raw in a string
    keys = lines[0].split(".")
    out = []
    for line in lines[1:]:
        if line:
            value = walk(json.loads(line), keys)
            out.append("null" if value is None else json.dumps(value, ensure_ascii=False, separators=(",", ":")))
    with open(f"{dst}/{name[:-3]}.out", "wb") as fh:
        fh.write(("\n".join(out) + "\n").encode("utf-8") if out else b"")


main()
