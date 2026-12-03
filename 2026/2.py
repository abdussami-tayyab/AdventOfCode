"""
Advent of Code 2026
Day 1: https://adventofcode.com/2026/day/2

Written By: Abdussami Tayyab (tayyab.abdussami@gmail.com)
"""

import sys

def main(program: str,) -> int:
  """
  Calculate the total number of waypoints to traverse the program given the colors sequence.
  """
  pattern = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
  }
  curr = 1
  total = 0

  for v in program.lower():
    if pattern[v] > curr:
      total += pattern[v] - curr
      curr = pattern[v]
    elif pattern[v] < curr:
      total = total + (len(pattern.items()) - abs(curr - pattern[v]))
      curr = pattern[v]
    elif pattern[v] == curr:
      total += len(pattern.items())

  return total


def reorderProgram(program: str) -> str:
  """
  Reorder the program to have a sequence of r, v, b, g, y, o as the order of colors for Part 2.
  e.g. rybryb would become rrbbyy. This is done to minimize the number of waypoints to traverse the program.

  Must be a better way to solve this.
"""
  colors = [0, 0, 0, 0, 0, 0]   # r, v, b, g, y, o counts

  for v in program.lower():
    if v == "r":
      colors[0] += 1
    elif v == "o":
      colors[5] += 1
    elif v == "y":
      colors[4] += 1
    elif v == "g":
      colors[3] += 1
    elif v == "b":
      colors[2] += 1
    elif v == "v":
      colors[1] += 1

  ordered_program = ""

  for idx, color in enumerate(colors):
    if idx == 0:
      ordered_program += "r" * color
    elif idx == 1:
      ordered_program += "v" * color
    elif idx == 2:
      ordered_program += "b" * color
    elif idx == 3:
      ordered_program += "g" * color
    elif idx == 4:
      ordered_program += "y" * color
    elif idx == 5:
      ordered_program += "o" * color

  return ordered_program


if __name__ == "__main__":
  if len(sys.argv) < 2:
    print("Part No. is missing, example command: python 2.py p1/p2")
    sys.exit(1)

  program = "rybryb"    # The program is hardcoded here, but it can be modified to read the actual input.

  print(main(program) if sys.argv[1] == "p1" else main(reorderProgram(program)))
