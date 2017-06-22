import argparse
import dramatiq
import logging
import random
import sys

logger = logging.getLogger("example")


@dramatiq.actor
def add(x, y):
    pass


def main(args):
    parser = argparse.ArgumentParser()
    parser.add_argument("count", type=int, help="the number of messages to enqueue")
    args = parser.parse_args()
    for _ in range(args.count):
        add.send(random.randint(0, 1000), random.randint(0, 1000))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
