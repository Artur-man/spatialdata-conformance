#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10,<4"
# ///

from argparse import ArgumentParser
import logging
import sys

def main(raw_args: None | list[str] = None):
    parser = ArgumentParser()
    parser.add_argument(
        "--version",
        "-v",
        action="append",
        help="which version",
    )
    
    print("success!")
    sys.exit(0)

if __name__ == "__main__":
    main()