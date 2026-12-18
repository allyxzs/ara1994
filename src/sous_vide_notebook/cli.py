"""CLI: demo | bath <file.json> | grafico [path] | serve | --version [--lang en|pt|es]"""
import json, sys
from .core import plan, DEMO
from .grafico import grafico_svg
from .server import serve


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if "--lang" in args:
        i = args.index("--lang")
        lang = args[i + 1] if i + 1 < len(args) else ""
        if lang not in ("en", "pt", "es"):
            print("error: --lang must be en|pt|es", file=sys.stderr)
            return 2
        del args[i:i + 2]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1994 1.0.0")
        elif cmd == "demo":
            print(json.dumps(plan(DEMO), indent=2, ensure_ascii=False))
        elif cmd == "bath":
            with open(args[1], encoding="utf-8") as f:
                print(json.dumps(plan(json.load(f)), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(path, "w", encoding="utf-8") as f:
                f.write(grafico_svg())
            print(path)
        elif cmd == "serve":
            serve()
        else:
            print(__doc__, file=sys.stderr)
            return 2
    except (ValueError, OSError, IndexError, json.JSONDecodeError) as exc:
        print("error:", exc, file=sys.stderr)
        return 1
    return 0
