from flask import Flask, redirect, url_for
import random

app = Flask(__name__)

facts_list = ["Most people suffering from technology addiction experience severe stress when they are out of network coverage or unable to use their devices.","According to a 2018 study, more than 50% of people aged 18 to 34 consider themselves addicted to their smartphones.","Studying technology Addiction is one of the most relevant areas of scientific research at the present time.","According to a 2019 study, more than 60% of people respond to work messages on their smartphones within 15 minutes of doing so., how they got out of work.","One of the ways to combat technology addiction is to find activities that bring pleasure and improve mood.","Elon Musk claims that social networks are designed to keep us inside the platform so that we spend as much time as possible watching content.","Elon Musk also advocates for the regulation of social media and the protection of users personal data. He argues that social media collects a huge amount of information about us, which can then be used to manipulate our thoughts and behavior.",]

@app.route("/random_fact")
def hello_world():
    return f'<p>{random.choice(facts_list)}</p>'


@app.route("/")
def home():
    return '<a href="random_fact">fact</a>'

@app.route("/secret")
def secret():
    return "<h1>Ты нашёл тайную страницу!</h1>"

app.run(debug=True)
