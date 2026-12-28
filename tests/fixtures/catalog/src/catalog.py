"""Search a fixed, public demonstration catalog. No network or storage."""
import argparse


def search(query):
    term = query.strip().casefold()
    return [name for name in ("Tea", "Coffee", "Mint tea") if term in name.casefold()]


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("query", nargs="?", default="")
    matches = search(cli.parse_args().query)
    print("\n".join(matches) if matches else "No matches")


if __name__ == "__main__":
    main()
