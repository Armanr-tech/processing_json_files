#!/usr/bin/env python3

import argparse
import json
import sys


def get_sort_value(item, keys):
    """Return a tuple of sorting values for a JSON object."""

    values = []

    for key in keys:
        if isinstance(item, dict):
            values.append(item[key])

        elif isinstance(item, list):
            values.append(item[int(key)])

        else:
            raise TypeError(
                "JSON objects must be dictionaries or lists."
            )

    return tuple(values)


def main():
    parser = argparse.ArgumentParser(
        description="Sort JSON Lines by one or more dictionary keys or list indices."
    )

    parser.add_argument(
        "--key",
        nargs="+",
        required=True,
        help="One or more dictionary keys or list indices to sort by"
    )

    parser.add_argument(
        "--descending",
        action="store_true",
        help="Sort from highest to lowest"
    )

    args = parser.parse_args()

    data = [
        json.loads(line)
        for line in sys.stdin
        if line.strip()
    ]

    data.sort(
        key=lambda item: get_sort_value(item, args.key),
        reverse=args.descending
    )

    for item in data:
        print(json.dumps(item))


if __name__ == "__main__":
    main()
