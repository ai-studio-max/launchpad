from flask import Flask
import random

app = Flask(__name__)

HERO_NAME = "Nishi"

def generate_hero():
	roles = ["Warrior","Mage","Rouge","Healer"]
	chosen_role = random.choice(roles)
	strength = random.randint(1,20)
	intelligence = random.randint(1,20)
	luck = random.randint(1,20)
	hero_info = " Hero: " + HERO_NAME + " the " + chosen_role + " | " + " Strength: " + (str(strength)) + " | " + " Luck: " + (str(luck)) + " | " + " Intelligence: " + (str(intelligence))
	return hero_info

@app.route("/")
def welcome():
	welcome_message = "Wekcome to the Adventure Engine!"
	return welcome_message

@app.route("/hero")
def hero():
	character_name = generate_hero()
	return character_name

@app.route("/adventure")
def adventure():
	with open("adventures.txt", "r") as f:
		all_quests = f.readlines()

	chosen_quest = random.choice(all_quests)

	with open("adventure_log.txt", "a") as log:
		log.write(chosen_quest)

	result_text = HERO_NAME + " Adventure:\n " + chosen_quest
	return result_text

@app.route("/history")
def history():
	try:
		with open("adventure_log.txt","r") as file:
			adventures = file.readlines()
		
		result = "Nishi's Adventure Log:\n"
		number = 1
		for line in adventures:
			result = result + str(number) + "." + line.strip() + "\n"
			number = number + 1
		return result
	except FileNotFoundError:
		return "No adventures yet for Nishi! Visit /adventure to go on your first quest."

@app.route("/about")
def about():
	return "This app tracks your text-based adventures! It was built by Nishi, a student learning python."

if __name__=="__main__":
	app.run(debug=True)	
