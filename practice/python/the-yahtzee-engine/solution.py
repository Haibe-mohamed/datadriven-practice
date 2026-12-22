
from collections import Counter


def score_yahtzee(dice):
  if len(dice) != 5 or not all(1 <= d <= 6 for d in dice):
    raise ValueError("Need exactly 5 dice with values 1-6")

  counts = Counter(dice)
  total = sum(dice)
  unique = set(dice)
  pattern = sorted(counts.values())
  most = max(counts.values())

  names = ["ones", "twos", "threes", "fours", "fives", "sixes"]

  scores = {
    name: counts[face] * face
    for face, name in enumerate(names, start=1)
  }

  scores["three_of_a_kind"] = total if most >= 3 else 0
  scores["four_of_a_kind"] = total if most >= 4 else 0
  scores["full_house"] = 25 if pattern == [2, 3] else 0

  scores["small_straight"] = (
    30 if any(
      {n, n+1, n+2, n+3} <= unique
      for n in (1, 2, 3)
    ) else 0
  )

  scores["large_straight"] = (
    40 if len(unique) == 5 and max(dice) - min(dice) == 4
    else 0
  )

  scores["yahtzee"] = 50 if most == 5 else 0
  scores["chance"] = total

  return scores


# STEP 1: Define test_hands FIRST
test_hands = {
  "Three of a kind": [1, 1, 1, 2, 3],
  "Four of a kind": [4, 4, 4, 4, 2],
  "Full house": [2, 2, 3, 3, 3],
  "Small straight": [1, 2, 3, 4, 6],
  "Large straight": [2, 3, 4, 5, 6],
  "Yahtzee": [5, 5, 5, 5, 5],
  "Chance": [1, 3, 4, 5, 6]
}


# STEP 2: Run the tests
for label, hand in test_hands.items():
  print("\n", label, hand)
  print(score_yahtzee(hand))
  print("-" * 50)
