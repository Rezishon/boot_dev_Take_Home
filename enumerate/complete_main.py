def get_leaderboard(players: list[str]) -> list[str]:
    ranked_players = []

    for rank, player in enumerate(players, start=1):
        ranked_players.append(f"{rank}.{player}")

    return ranked_players
