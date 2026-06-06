# ==========================================================
# ULTIMATE SECRET AUCTION
# Angela Yu Day 9 - Ultimate Edition
# Part 1
# ==========================================================

import os
import time
import json
from datetime import datetime

# ==========================================================
# COLORS
# ==========================================================

RESET = "\033[0m"
BOLD = "\033[1m"

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"

# ==========================================================
# FILES
# ==========================================================

DATABASE = "auction_database.json"

# ==========================================================
# ASCII ART
# ==========================================================

def banner():
    print(CYAN + BOLD)

    print(r"""
██╗   ██╗██╗  ████████╗██╗███╗   ███╗ █████╗ ████████╗███████╗
██║   ██║██║  ╚══██╔══╝██║████╗ ████║██╔══██╗╚══██╔══╝██╔════╝
██║   ██║██║     ██║   ██║██╔████╔██║███████║   ██║   █████╗
██║   ██║██║     ██║   ██║██║╚██╔╝██║██╔══██║   ██║   ██╔══╝
╚██████╔╝███████╗██║   ██║██║ ╚═╝ ██║██║  ██║   ██║   ███████╗
 ╚═════╝ ╚══════╝╚═╝   ╚═╝╚═╝     ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝

 █████╗ ██╗   ██╗ ██████╗████████╗██╗ ██████╗ ███╗   ██╗
██╔══██╗██║   ██║██╔════╝╚══██╔══╝██║██╔═══██╗████╗  ██║
███████║██║   ██║██║        ██║   ██║██║   ██║██╔██╗ ██║
██╔══██║██║   ██║██║        ██║   ██║██║   ██║██║╚██╗██║
██║  ██║╚██████╔╝╚██████╗   ██║   ██║╚██████╔╝██║ ╚████║
╚═╝  ╚═╝ ╚═════╝  ╚═════╝   ╚═╝   ╚═╝ ╚═════╝ ╚═╝  ╚═══╝

╔════════════════════════════════════════════════════════════╗
║             💰  ULTIMATE SECRET AUCTION  💰              ║
║                                                            ║
║             "Only the highest bid survives."              ║
╚════════════════════════════════════════════════════════════╝

                 _______________________
                /______________________/
               ||                      ||
               ||      __________      ||
               ||     | $$$$$$$ |      ||
               ||     | AUCTION |      ||
               ||     |_________|      ||
               ||          ||          ||
               ||       .-====-.       ||
               ||      /  ()   \      ||
               ||     /_________\     ||
               ||          ||          ||
               ||       ___||___       ||
               ||______/_______\_______||

""")

    print(RESET)


# ==========================================================
# UTILITY FUNCTIONS
# ==========================================================

def clear():
    os.system("cls" if os.name == "nt" else "clear")


def line():
    print(YELLOW + "=" * 65 + RESET)


def pause():
    input(CYAN + "\nPress ENTER to continue..." + RESET)


def slow_print(text, delay=0.015):
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(delay)
    print()


# ==========================================================
# DATABASE
# ==========================================================

def create_database():
    if not os.path.exists(DATABASE):

        data = {
            "history": [],
            "achievements": {
                "first_auction": False,
                "five_auctions": False,
                "ten_auctions": False
            }
        }

        with open(DATABASE, "w") as file:
            json.dump(data, file, indent=4)


def load_database():
    create_database()

    with open(DATABASE, "r") as file:
        return json.load(file)


def save_database(data):
    with open(DATABASE, "w") as file:
        json.dump(data, file, indent=4)


# ==========================================================
# SAVE AUCTION
# ==========================================================

def save_auction(database, winner, amount):

    database["history"].append(
        {
            "winner": winner,
            "amount": amount,
            "time": str(datetime.now())
        }
    )

    total = len(database["history"])

    if total >= 1:
        database["achievements"]["first_auction"] = True

    if total >= 5:
        database["achievements"]["five_auctions"] = True

    if total >= 10:
        database["achievements"]["ten_auctions"] = True

    save_database(database)


# ==========================================================
# ACHIEVEMENTS
# ==========================================================

def show_achievements(database):

    clear()
    banner()

    print(MAGENTA + BOLD)
    print("ACHIEVEMENTS")
    print(RESET)

    line()

    achievements = database["achievements"]

    if achievements["first_auction"]:
        print("🏆 First Auction Completed")
    else:
        print("🔒 First Auction Completed")

    if achievements["five_auctions"]:
        print("🏆 Auction Veteran")
    else:
        print("🔒 Auction Veteran")

    if achievements["ten_auctions"]:
        print("🏆 Auction Master")
    else:
        print("🔒 Auction Master")

    line()
    pause()


# ==========================================================
# HISTORY
# ==========================================================

def show_history(database):

    clear()
    banner()

    print(GREEN + BOLD + "AUCTION HISTORY\n" + RESET)

    if len(database["history"]) == 0:
        print("No auctions played yet.")

    else:

        number = 1

        for item in database["history"]:

            print(
                f"{number}. "
                f"{item['winner']} "
                f"| ₹{item['amount']} "
                f"| {item['time']}"
            )

            number += 1

    line()
    pause()


# ==========================================================
# STATISTICS
# ==========================================================

def show_statistics(bids):

    line()

    total = sum(bids.values())

    average = total / len(bids)

    print(BLUE + BOLD)
    print("AUCTION STATISTICS")
    print(RESET)

    print(f"Total Bidders : {len(bids)}")
    print(f"Highest Bid   : ₹{max(bids.values())}")
    print(f"Lowest Bid    : ₹{min(bids.values())}")
    print(f"Average Bid   : ₹{average:.2f}")
    print(f"Total Money   : ₹{total}")

    line()


# ==========================================================
# LEADERBOARD
# ==========================================================

def show_leaderboard(bids):

    print(CYAN + BOLD)
    print("\nLEADERBOARD\n")
    print(RESET)

    ranking = sorted(
        bids.items(),
        key=lambda x: x[1],
        reverse=True
    )

    position = 1

    for name, amount in ranking:

        print(
            f"{position}. "
            f"{name:<20} "
            f"₹{amount}"
        )

        position += 1
      # ==========================================================
# RANDOM QUOTES
# ==========================================================

QUOTES = [
    "Fortune favors the bold bidder.",
    "Only one bidder can leave victorious.",
    "A small bid may lose a great treasure.",
    "Gold follows courage.",
    "The auction never lies.",
    "Bid wisely. Regret lasts forever.",
    "Every champion started with one bid.",
    "The highest number writes history."
]


def random_quote():
    import random

    print()
    print(
        MAGENTA +
        '"' + random.choice(QUOTES) + '"' +
        RESET
    )
    print()


# ==========================================================
# MAIN AUCTION
# ==========================================================

def start_auction(database):

    bids = {}

    clear()
    banner()

    slow_print("Welcome to the Ultimate Secret Auction!")
    random_quote()

    while True:

        line()

        # -----------------------------
        # NAME
        # -----------------------------

        while True:

            name = input(
                CYAN +
                "Enter bidder name: " +
                RESET
            ).strip()

            if name == "":
                print(
                    RED +
                    "Name cannot be empty." +
                    RESET
                )

            elif name in bids:
                print(
                    RED +
                    "This bidder already exists." +
                    RESET
                )

            else:
                break

        # -----------------------------
        # BID
        # -----------------------------

        while True:

            try:

                bid = int(
                    input(
                        CYAN +
                        "Enter bid amount (₹): " +
                        RESET
                    )
                )

                if bid <= 0:

                    print(
                        RED +
                        "Bid must be greater than zero."
                        + RESET
                    )

                    continue

                break

            except:

                print(
                    RED +
                    "Enter a valid number."
                    + RESET
                )

        bids[name] = bid

        print(
            GREEN +
            "\nBid recorded successfully!"
            + RESET
        )

        line()

        while True:

            another = input(
                "Any other bidders? (yes/no): "
            ).lower()

            if another in ["yes", "y"]:
                clear()
                banner()
                break

            elif another in ["no", "n"]:
                break

            else:
                print("Please type yes or no.")

        if another in ["no", "n"]:
            break

    # ==================================================
    # WINNER
    # ==================================================

    clear()
    banner()

    highest = max(bids.values())

    winners = []

    for person in bids:

        if bids[person] == highest:
            winners.append(person)

    line()

    if len(winners) == 1:

        winner = winners[0]

        print(
            GREEN +
            BOLD +
            "\n🏆 WINNER 🏆\n" +
            RESET
        )

        print(
            YELLOW +
            f"{winner} wins with ₹{highest}"
            + RESET
        )

        save_auction(
            database,
            winner,
            highest
        )

    else:

        print(
            RED +
            BOLD +
            "\n⚠ TIE DETECTED ⚠\n"
            + RESET
        )

        print(
            "The following bidders tied:\n"
        )

        for player in winners:

            print(
                GREEN +
                f"- {player} (₹{highest})"
                + RESET
            )

        save_auction(
            database,
            "TIE",
            highest
        )

    show_statistics(bids)

    show_leaderboard(bids)

    pause()


# ==========================================================
# MAIN MENU
# ==========================================================

def main_menu():

    database = load_database()

    while True:

        clear()
        banner()

        print(
            GREEN +
            BOLD +
            "MAIN MENU\n"
            + RESET
        )

        print("1. Start New Auction")
        print("2. Auction History")
        print("3. Achievements")
        print("4. Exit")

        line()

        choice = input(
            CYAN +
            "Choose an option: "
            + RESET
        )

        if choice == "1":

            start_auction(
                database
            )

            database = load_database()

        elif choice == "2":

            show_history(
                database
            )

            database = load_database()

        elif choice == "3":

            show_achievements(
                database
            )

            database = load_database()

        elif choice == "4":

            clear()
            banner()

            slow_print(
                "Saving data..."
            )

            time.sleep(1)

            slow_print(
                "\nThank you for using"
            )

            print()

            print(
                GREEN +
                BOLD +
                "ULTIMATE SECRET AUCTION"
                + RESET
            )

            print()

            random_quote()

            break

        else:

            print(
                RED +
                "Invalid choice."
                + RESET
            )

            time.sleep(1)


# ==========================================================
# PROGRAM START
# ==========================================================

if __name__ == "__main__":

    main_menu()
