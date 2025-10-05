import sys
from flu.first_run import maybe_show_welcome
from flu.entry_point import entry_point


maybe_show_welcome(sys.argv)


if __name__ == "__main__":
    entry_point()
