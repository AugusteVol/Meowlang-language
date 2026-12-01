from pathlib import Path
import sys
from lark import Lark
from interpreter import MeowLangInterpreter

def main():
    filename = Path("program.meow")
    grammar = Path("syntax.lark").read_text()

    code = filename.read_text()
    parser = Lark(grammar, parser="lalr")
    tree = parser.parse(code)

    interpreter = MeowLangInterpreter()
    interpreter.transform(tree)


if __name__ == "__main__":
    main()