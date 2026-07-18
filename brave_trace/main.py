import sys
from brave_trace.core.engine import run_trace


def main():
    if len(sys.argv) != 3:
        print("Usage:")
        print("brave-trace trace <target>")
        return

    command = sys.argv[1].lower()
    target = sys.argv[2]

    if command != "trace":
        print(f"Unknown command: {command}")
        return

    run_trace(target)


if __name__ == "__main__":
    main()
    