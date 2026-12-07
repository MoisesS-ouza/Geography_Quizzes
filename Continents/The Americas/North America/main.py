import turtle
from turtle import Turtle
import pandas
import os

SAVE_FILE = 'saved_progress.csv'

screen = turtle.Screen()
screen.title('North American Countries Game')
image = 'North-America-Countries-Outline.gif'
screen.addshape(image)
turtle.shape(image)

writer_pen = Turtle()
writer_pen.hideturtle()
writer_pen.penup()

data = pandas.read_csv('North America Countries.csv')
country_names_list = data['country'].to_list()
coordinates_x = data['x'].to_list()
coordinates_y = data['y'].to_list()


data_dictionary = {}
for i in range(len(country_names_list)):
    country = country_names_list[i]
    coordinate_x = coordinates_x[i]
    coordinate_y = coordinates_y[i]
    data_dictionary[country] = (coordinate_x, coordinate_y)

if os.path.exists(SAVE_FILE):
    saved_data = pandas.read_csv(SAVE_FILE)
    correct_guesses = saved_data['country'].to_list()
    for country in correct_guesses:
        if country in data_dictionary:
            writer_pen.goto(data_dictionary[country])
            writer_pen.write(country, align='center', font=('Arial', 9, 'bold'))
else:
    correct_guesses = []

while len(correct_guesses) < len(country_names_list):
    answer_country = screen.textinput(title=f'{len(correct_guesses)}/{len(country_names_list)} Countries Correct', prompt="What's another country's name?")

    if answer_country is None:
        break

    answer_country = answer_country.strip().title()

    if answer_country.lower() == 'exit':
        missing_countries = []
        for country in country_names_list:
            if country not in correct_guesses:
                missing_countries.append(country)
        new_data = pandas.DataFrame(missing_countries)
        new_data.to_csv('countries_to_learn.csv')
        break
    if answer_country in data_dictionary and answer_country not in correct_guesses:
        writer_pen.goto(data_dictionary[answer_country])
        writer_pen.write(answer_country, align='center', font=('Arial', 9, 'bold'))
        correct_guesses.append(answer_country)

        progress_data = pandas.DataFrame({'country': correct_guesses})
        progress_data.to_csv(SAVE_FILE)

if len(correct_guesses) == len(data_dictionary) and os.path.exists(SAVE_FILE):
    os.remove(SAVE_FILE)

