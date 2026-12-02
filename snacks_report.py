def main():
    rows = []    # list of valid rows: [name, snack, amount]
    sold = {}    # name -> amount
    kinds = {}   # snack -> list of names

    try:
        with open("snacks.txt") as file:
            # 3.a Reading records
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                fields = line.split(",")
                if len(fields) != 3:
                    continue
                name = fields[0].strip()
                snack = fields[1].strip()
                try:
                    amount = int(fields[2].strip())
                except ValueError:
                    continue

                rows.append([name, snack, amount])
                sold[name] = amount
                if snack not in kinds:
                    kinds[snack] = []
                kinds[snack].append(name)
    except FileNotFoundError:
        print("File not found.")
        return

    print(len(rows))
    print("Sold:", sold)
    print("Kinds:", kinds)
    print(len(kinds.get("chips", [])))

    # 3.b Who bought a lot
    with open("big.txt", "w") as out:
        for row in rows:
            if row[2] >= 3:
                out.write(row[0] + "\n")


if __name__ == "__main__":
    main()
