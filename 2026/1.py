"""
Advent of Code 2026
Day 1: https://adventofcode.com/2026/day/1

Written By: Abdussami Tayyab (tayyab.abdussami@gmail.com)
"""

from collections import defaultdict
import sys


def read_input(file_name):
  """
  Read values from the file, simply by splitting lines and mapping them to ints.
  """
  with open(file_name, "r") as f:
    values = [int(x) for x in f.read().splitlines()]
    f.close()

  return values


def fetch_counts_of_values(values):
  """
  Store count of each value in a collection to sort later.
  """
  arr = defaultdict(int)
  for value in values:
    arr[value] += 1

  return arr

def main():
  if len(sys.argv) < 3:
    print("Filename or part no. is missing, example command: python 1.py 1.ex p1")
    return

  # Keep a part 1/2 tracker
  p1 = True if sys.argv[2] == "p1" else False

  # Read values from file
  values = read_input(sys.argv[1])
  # Count number of each value in list
  counts = fetch_counts_of_values(values)
  # Sort values according to part
  if p1:
    counts = sorted(counts.items(), key=lambda item: item[1], reverse=True)
  else:
    counts = sorted(counts.items(), key=lambda item: item[1])

  print(f"{'P1' if p1 else 'P2'}: {counts[0][0]*counts[1][0]*counts[2][0]}")


if __name__ == "__main__":
  main()
