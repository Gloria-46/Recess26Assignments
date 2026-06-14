winner = input("Enter the country that will the 2026 FIFA World Cup: ").title()

group_a = ["South Africa", "Mexico", "Korea Republic", "Czechia"]
group_b = ["Canada", "Bosnia and Herzegovina", "Qatar", "Switzerland"]
group_c = ["Brazil", "Morocco", "Haiti", "Scotland"]
group_d = ["USA", "Paraguay", "Australia", "Turkiye"]
group_e = ["Germany", "Curaçao", "Cote d'Ivoire", "Ecuador"]
group_f = ["Netherlands", "Sweden", "Japan", "Tunisia"]
group_g = ["Belgium", "Egypt", "IR Iran", "New Zealand"]
group_h = ["Spain", "Carbo Verde", "Uruguay", "Saudi Arabia"]
group_i = ["France", "Senegal", "Iraq", "Norway"]
group_j = ["Argentina", "Algeria", "Austria", "Jordan"]
group_k = ["Portugal", "Uzbekistan", "DR Congo", "Colombia"]
group_l = ["England", "Ghana", "Panama", "Croatia"]

groups = [group_a, group_b, group_c, group_d, group_e, group_f, group_g, group_h, group_i, group_j, group_k, group_l]

# Use while loops to find the group and ask match questions.
found = False
user_group = None
index = 0

while index < len(groups):
    group = groups[index]
    group_letter = chr(65 + index)
    member_index = 0

    while member_index < len(group):
        country = group[member_index]

        if country.lower() == winner.lower():
            print(f"\n{winner} is in Group {group_letter}")
            user_group = group
            found = True
            break

        member_index += 1

    if found:
        break

    index += 1

if found:
    print(f"\nGroup Stage - Will {winner} win against these opponents?")
    wins = 0
    opponent_index = 0

    while opponent_index < len(user_group):
        country = user_group[opponent_index]

        if country.lower() == winner.lower():
            opponent_index += 1
            continue

        while True:
            prediction = input(f"Will {winner} beat {country}? (yes/no): ").strip().lower()

            if prediction == "yes":
                print(f"✓ {winner} beats {country}!")
                wins += 1
                break
            elif prediction == "no":
                print(f"✗ {winner} loses to {country}.")
                break
            else:
                print("Invalid input. Please answer yes or no.")
                pass
                continue

        opponent_index += 1

    print(f"\n{winner} predicted wins in group stage: {wins}/3")

    if wins >= 2:
        print(f"{winner} qualifies for the round of 32.")
        stages = [
            "round of 16",
            "quarter-finals",
            "semi-finals",
            "final"
        ]
        stage_index = 0
        survived = True

        while stage_index < len(stages):
            stage_name = stages[stage_index]

            while True:
                progression = input(f"Will {winner} progress to the {stage_name}? (yes/no): ").strip().lower()

                if progression == "yes":
                    print(f"{winner} progresses to the {stage_name}.")
                    break
                elif progression == "no":
                    print(f"{winner} does not progress to the {stage_name}.")
                    survived = False
                    break
                else:
                    print("Invalid input. Please answer yes or no.")
                    pass
                    continue

            if not survived:
                break

            stage_index += 1

        if survived:
            print(f"\n{winner} reaches the World Cup final and wins the tournament!")
            print("Congratulations! Your country is the World Cup 2026 champion.")
        else:
            print(f"\n{winner} is eliminated before winning the World Cup.")
    else:
        print(f"{winner} does not qualify for the round of 32.")
else:
    print(f"{winner} did not qualify for the 2026 FIFA World Cup.")