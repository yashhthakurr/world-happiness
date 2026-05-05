import csv

with open("world_happiness.csv", "r") as file:
    reader = csv.DictReader(file)

    filtered = []

    for row in reader:
        country = row["country"]
        year = int(row["year"])
        rank_in_year = int(row["rank_in_year"])
        happiness_score = float(row["happiness_score"])

        if year > 2011 and rank_in_year < 11:
            filtered.append(row)
        else:
            pass

with open("Happiness.txt","w") as file:
    for countries in filtered:
        file.write(
            f"Year: {countries['year']}, Rank: {countries['rank_in_year']}, "
            f"Country: {countries['country']}, Happiness Score: {countries['happiness_score']}\n"
        )
