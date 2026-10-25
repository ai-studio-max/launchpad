from flask import Flask
import random
app = Flask(__name__)

HERO_NAME = "Antara"

@app.route("/")
def home():
	return ''' <pre> 
Welcome to the Adventure Engine!
		
Available routes:
 /hero - Generate your hero
 /adventure - Go on a random quest
 /history - View past adventures
 /about - About this app </pre> '''
	
@app.route("/hero")
def generate_hero():
	intelligence = random.randint(1, 20)
	strength = random.randint(1, 20)
	luck = random.randint(1, 20)	
	roles = ["Warrior", "Mage", "Rogue", "Healer"]
	role = random.choice(roles)
	return f''' <pre>
Hero: {HERO_NAME} the {role}
Strength: {strength} | Intelligence: {intelligence} | Luck: {luck} </pre> '''
@app.route("/adventure")
def adventure():
	file = open("adventures.txt")
	Adventure = random.choice(file.readlines())
	file.close()
	newfile = open("adventure_log.txt","a")
	newfile.write(f"{Adventure}")
	newfile.close()
	return f'''<pre>
{HERO_NAME}'s adventure:
{Adventure}</pre>'''
@app.route("/history")
def history():
	log = open("adventure_log.txt")
	History = log.read()
	return f'''<pre>{History}
</pre>'''
@app.route("/about")
def description():
	return "This app generates a hero, generates quests, and keeps track of the quests. This app was created by Antara."

























if __name__ == "__main__":
	app.run(debug=True)