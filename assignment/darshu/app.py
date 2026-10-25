import os
import random
from flask import Flask, Response

app = Flask("AdventureApp")

HERO_NAME = "Darshu"


def generate_hero():
    roles = []
    try:
        with open("roles.txt") as f:
            roles = [l.strip() for l in f if l.strip()]
    except FileNotFoundError:
        pass

    if not roles:
        roles = ["Warrior", "Mage", "Rogue", "Healer"]

    role = random.choice(roles)
    str_val = random.randint(1, 20)
    int_val = random.randint(1, 20)
    luck = random.randint(1, 20)

    return f"Hero: {HERO_NAME} the {role}\nStrength: {str_val} | Intelligence: {int_val} | Luck: {luck}"


@app.route("/")
def home():
    welcome_message = """Welcome to the Adventure Engine!

Available routes:
  /hero        - Generate your hero
  /adventure   - Go on a random quest
  /history     - View past adventures
  /about       - About this app
  /stats       - View total adventure count
  /reset       - Clear your adventure history"""
    return Response(welcome_message, mimetype="text/plain")


@app.route("/hero")
def hero():
    return Response(generate_hero(), mimetype="text/plain")


@app.route("/adventure")
def adventure():
    quests = []
    try:
        with open("adventures.txt") as f:
            quests = [l.strip() for l in f if l.strip()]
    except FileNotFoundError:
        pass

    if not quests:
        quests = [
		"Stumbled upon a giant pigeon that wanted to dance with you. ",
		"Followed a stray cat into to a chest of gold.",
		"Discovered a sword in a cave.",
		"Found a map for buried treasure in a forest.",
		"Slipped on a banana peel and broke your arm.",
		"Found a magical wand that lets you do magic.",
        ]

    quest = random.choice(quests)
    roll = random.randint(1, 20)
    result = "SUCCESS" if roll <= 10 else "FAILED"

    response_text = f"{HERO_NAME}'s Adventure [{result}]:\n{quest}"

    with open("adventure_log.txt", "a") as f:
        f.write(f"[{result}] {quest}\n")

    return Response(response_text, mimetype="text/plain")


@app.route("/history")
def history():
    try:
        with open("adventure_log.txt") as f:
            logs = [l.strip() for l in f if l.strip()]

        if not logs:
            return Response(
                f"No adventures yet for {HERO_NAME}. Go to /adventure to start your first quest.",
                mimetype="text/plain",
            )

        history_lines = [f"{HERO_NAME}'s Adventure Log:"]
        for i, log in enumerate(logs, start=1):
            history_lines.append(f"{i}. {log}")

        return Response("\n".join(history_lines), mimetype="text/plain")

    except FileNotFoundError:
        return Response(
            f"No adventures yet for {HERO_NAME}. Go to /adventure to start your first quest.",
            mimetype="text/plain",
        )


@app.route("/about")
def about():
    about_info = f"""Adventure Engine
Built by: {HERO_NAME}
Description: A Flask web service that creates heroes and sends them on random quests"""
    return Response(about_info, mimetype="text/plain")


@app.route("/stats")
def stats():
    try:
        with open("adventure_log.txt") as f:
            count = len([l for l in f if l.strip()])
    except FileNotFoundError:
        count = 0
    return Response(
        f"{HERO_NAME} has been on {count} adventures so far!", mimetype="text/plain"
    )


@app.route("/reset")
def reset():
    if os.path.exists("adventure_log.txt"):
        os.remove("adventure_log.txt")
        return Response("Adventure log cleared!", mimetype="text/plain")
    return Response("No history to delete, do /adventure to start your first quest!", mimetype="text/plain")


if __name__ == "__main__":
    app.run(debug=True)