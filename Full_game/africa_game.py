import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import os
import pandas

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'Data', 'Africa')

COUNTRIES_FILE = os.path.join(DATA_DIR, 'Africa-countries.csv')
SAVE_FILE = os.path.join(DATA_DIR, 'Africa_saved_progress.csv')
LEARN_FILE = os.path.join(DATA_DIR, 'countries_to_learn.csv')

class AfricaGame(tk.Toplevel):
    def __init__(self, root, parent):
        super().__init__(root)
        self.root = root
        self.parent = parent
        self.protocol('WM_DELETE_WINDOW', self.close_program)
        self.title('Continents')
        self.geometry('900x825')
        self.configure(bg='lightblue')

        self.blue_hover = '#6B7AC1'
        self.header_body = "#969EC7"
        self.buttons_body = "#777C92"
        self.button_icon = "#E7E7E7"


        self.africa_blank = tk.PhotoImage(file='images/Africa-Countries-Blank-Map.gif')
        self.previous_btn_image = tk.PhotoImage(file='images/Back_button.png')

        data = pandas.read_csv(COUNTRIES_FILE)
        self.positions = {
            country: (x, y)
            for country, x, y in zip(data['country'], data['x'], data['y'])
        }
        self.correct_guesses = []
        
        self.grid_columnconfigure(0, weight=1)

        self.setup_styles()
        self.create_widgets()
        self.after(100, self.ask_saved_game)    

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        style.configure('Entryframe.TFrame', background='lightblue')
        style.configure('Country.TLabel', background=self.buttons_body)

        style.configure('Previouspagebtn.TButton', background='lightblue', borderwidth=0)

    def create_widgets(self):
        self.entry_frame = ttk.Frame(self, style='Entryframe.TFrame')
        self.entry_frame.grid(row=1, column=0, pady=10)

        self.entry_title = ttk.Label(self.entry_frame, text='Country:', font=('Verdana', 15, 'bold'), style='Country.TLabel')
        self.entry_title.grid(row=0, column=0, padx=(0, 8))

        self.canvas = tk.Canvas(self, width=750, height=750, bg='lightblue', highlightthickness=0)
        self.canvas.grid(row=0, column=0)
        self.canvas.create_image(375, 375, image=self.africa_blank)

        self.answer_entry = ttk.Entry(self.entry_frame, width=15, font=('Verdana', 15, 'bold'))
        self.answer_entry.grid(row=0, column=1, padx=(0, 10), ipady=3)
        self.answer_entry.bind('<Return>', self.check_answer)

        self.submit_button = ttk.Button(self.entry_frame, text='Submit', command=self.check_answer)
        self.submit_button.grid(row=0, column=2, padx=(8, 0))

        self.exit_button = ttk.Button(self, text='Exit', command=self.exit_game)
        self.exit_button.grid(row=1, column=0, sticky='e', padx=10, pady=10)

        self.previous_page_btn = ttk.Button(self, image=self.previous_btn_image, style='Previouspagebtn.TButton', command=self.go_back)
        self.previous_page_btn.grid(row=0, column=0, sticky='nw', padx=10, pady=10)

    def write_country(self, country):
        x, y = self.positions[country]
        self.canvas.create_text(375 + x, 375 - y, text=country, anchor='s', font=('Arial', 9, 'bold'))

    def load_progress(self):
        if os.path.exists(SAVE_FILE):
            saved = pandas.read_csv(SAVE_FILE)
            for country in saved['country']:
                self.correct_guesses.append(country)
                self.write_country(country)

    def update_title(self):
        self.title(f'{len(self.correct_guesses)}/{len(self.positions)} Countries')

    def check_answer(self, event=None):
        answer = self.answer_entry.get().strip().title()
        self.answer_entry.delete(0, tk.END)

        for country in self.positions:
            if country.title() == answer and country not in self.correct_guesses:
                self.correct_guesses.append(country)
                self.write_country(country)
                self.update_title()
                self.save_progress()

        if len(self.correct_guesses) == len(self.positions):
            self.finish_game()

    def ask_saved_game(self):
        if os.path.exists(SAVE_FILE) and len(pandas.read_csv(SAVE_FILE)) > 0:
            resume = messagebox.askyesno(
                'Saved game',
                'Do you want to continue your saved game?\nChoosing "No" starts a new one.',
                parent=self
            )

            if resume:
                self.load_progress()
            else:
                os.remove(SAVE_FILE)

        self.update_title()
        self.answer_entry.focus_set()

    def save_progress(self):
        if len(self.correct_guesses) < len(self.positions):
            pandas.DataFrame({'country': self.correct_guesses}).to_csv(SAVE_FILE)

    def go_back(self):
        self.save_progress()
        self.parent.deiconify()
        self.destroy()

    def close_program(self):
        self.save_progress()
        self.root.destroy()

    def exit_game(self):
        missing = [c for c in self.positions if c not in self.correct_guesses]
        pandas.DataFrame({'country': missing}).to_csv(LEARN_FILE, index=False)
        self.root.back_to_first()

    def finish_game(self):
        if os.path.exists(SAVE_FILE):
            os.remove(SAVE_FILE)
        self.answer_entry.state(['disabled'])
        self.title('You named every country!')
        self.after(2000, self.root.back_to_first)