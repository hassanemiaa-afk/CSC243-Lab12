def points_by_team(scores, teams):
    totals = {}
    for team in teams:
        total = 0
        for player in teams[team]:
            total += scores[player]
        totals[team] = total
    return totals


def main():
    scores = {}
    teams = {}

    with open("players.txt") as file:
        for line in file:
            fields = line.split()
            if len(fields) == 0:
                continue
            name = fields[0]
            points = int(fields[1])
            team = fields[2]

            scores[name] = points
            if team not in teams:
                teams[team] = []
            teams[team].append(name)

    print(f"Scores: {scores}")
    print(f"Teams: {teams}")
    print(f"Points by team: {points_by_team(scores, teams)}")


main()