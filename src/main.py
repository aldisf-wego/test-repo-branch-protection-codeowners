# Sample source — changes here REQUIRE codeowner (@aldisf-wego) approval.
import sys


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "world"
    print(f"Hello, {name}! (from src/)")


if __name__ == "__main__":
    main()
