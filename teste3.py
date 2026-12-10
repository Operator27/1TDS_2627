import sys

class HelloWorld:
    def __init__(
        self, *strings,
        sep=" ", end="\n"
    ):
        for item in strings:
            sys.stdout.write(str(item) + sep)
        sys.stdout.write(end)

# -------------------------------------------------------------

HelloWorld("print")