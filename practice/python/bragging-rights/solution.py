def rank_players(scores):
  return sorted(scores.items(), key=lambda item: item[1], reverse=True)
