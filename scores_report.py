def main():
    records = []

    try:
        with open("scores.txt") as file:
            for line in file:
                fields = line.strip().split(",")
                if len(fields) != 2:
                    continue
                name = fields[0]
                try:
                    score = int(fields[1])
                except ValueError:
                    continue
                records.append([name, score])
    except FileNotFoundError:
        print("File not found.")
        return

    for record in records:
        if record[0] == "Karim":
            print(record[1])

    print(len(records))

    kept = []
    for record in records:
        if record[0] == "Maya":
            record[1] = 88
        if record[0] != "Nour":
            kept.append(record)

    with open("scores.txt", "w") as file:
        for record in kept:
            file.write(f"{record[0]},{record[1]}\n")

    with open("pass.txt", "w") as file:
        for record in kept:
            if record[1] >= 60:
                file.write(record[0] + "\n")


main()