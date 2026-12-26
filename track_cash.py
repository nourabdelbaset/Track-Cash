"""
Track Cash — a simple daily money tracker.

Made by Nour Ahmed AbdElBaset
Website: https://nour.is-a.dev
GitHub:  https://github.com/nourabdelbaset
Version 1.1
"""

import json
import os
import time

cash = 0
items = []
money = []

if os.path.exists("w.json"):
    with open("w.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    cash = data["cash"]
    items = data["items"]
    money = data["money"]


def save():
    data = {"cash": cash, "items": items, "money": money}
    with open("w.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def display():
    global cash
    print("Welcome to Track Cash")
    print("-" * 20)
    print("1 - Add cash")
    print("2 - Add item")
    print("3 - View report")
    print("4 - Developer info")
    print("5 - Reset for a new day")
    print("6 - Exit")
    ask = input("Enter an option: ")

    if ask == "1":
        clear()
        try:
            your_cash = int(input("How much money? "))
            if your_cash <= 0:
                print("Error: positive numbers only")
                time.sleep(2)
                return
        except ValueError:
            print("Error: this is not a number")
            time.sleep(2)
            return
        cash = your_cash
        save()

    elif ask == "2":
        clear()
        your_item = input("Enter item name: ")
        if your_item.strip() == "":
            clear()
            print("Error: item name is empty")
            time.sleep(2)
            return
        try:
            amount = int(input(f"Amount for {your_item}: "))
            if amount <= 0:
                print("Error: positive numbers only")
                time.sleep(2)
                return
        except ValueError:
            print("Error: this is not a number")
            time.sleep(2)
            return
        money.append(amount)
        items.append(your_item)
        save()

    elif ask == "3":
        clear()
        print("Your report:\n")
        print("_" * 20)
        for item, amount in zip(items, money):
            print(f"{item} = {amount} EGP")
        print("_" * 20)
        spent = sum(money)
        left = cash - spent
        print(f"You started with: {cash} EGP")
        print(f"You spent today:  {spent} EGP")
        print(f"You have left:    {left} EGP")

    elif ask == "4":
        clear()
        print("Made by: Nour Ahmed AbdElBaset")
        print("Website: https://nour.is-a.dev")
        print("GitHub:  https://github.com/nourabdelbaset")
        print("Version 1.1")

    elif ask == "5":
        clear()
        print("Ready for a new day")
        time.sleep(2)
        cash = 0
        items.clear()
        money.clear()
        save()

    elif ask == "6":
        exit()

    else:
        clear()
        if not ask.isdigit():
            print("Error: this is not an option")
        else:
            print("Error: number out of range")
        time.sleep(2)


if __name__ == "__main__":
    while True:
        display()
