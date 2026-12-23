import tkinter as tk
from tkinter import ttk
from continents import Continents

class Gamemode(tk.Toplevel):
    def __init__(self, root, parent):
        super().__init__(root)
        self.root = root
        self.parent = parent
        self.title('Gamemode')
        self.geometry('600x400')
        self.configure(bg='lightblue')

        self.blue_hover = '#6B7AC1'
        self.header_body = "#969EC7"
        self.buttons_body = "#777C92"
        self.button_icon = "#E7E7E7"

        self.continent_image = tk.PhotoImage(file='images/AfricanUnion-map.png')
        self.country_image = tk.PhotoImage(file='images/South_Korea.png')
        self.previous_btn_image = tk.PhotoImage(file='images/Back_button.png')

        self.grid_columnconfigure(0, weight=1)

        self.setup_styles()
        self.create_widgets()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        style.configure('Selection.TLabel', background=self.header_body)

        style.configure('Selection.TFrame', background=self.header_body)

        style.configure('Previouspagebtn.TButton', background=self.header_body, borderwidth=0)

        style.configure('Button.TFrame', background='lightblue')

        style.configure('ContinentButton.TButton', padding=(20, 20), background=self.button_icon, font=('Verdana', 16, 'bold'))

        style.configure('CountryButton.TButton', padding=(20, 42), background=self.button_icon, font=('Verdana', 16, 'bold'))

    def create_widgets(self):

        header = ttk.Frame(self, padding=15, style='Selection.TFrame')
        header.grid(row=0, column=0, pady=10, sticky='ew')
        header.grid_columnconfigure(0, weight=1)

        button_frame = ttk.Frame(self, padding=15, style='Button.TFrame')
        button_frame.grid(row=1, column=0)
        
        selection_label = ttk.Label(header, text='Select the gamemode:', font=('Verdana', 23, 'bold'), anchor='center', style='Selection.TLabel')
        selection_label.grid(row=0, column=0, sticky='ew')

        previous_page_btn = ttk.Button(header, image=self.previous_btn_image, style='Previouspagebtn.TButton', command=self.go_back)
        previous_page_btn.place(relx=0.0, rely=0.5, x=10, anchor='w')
        header.grid_rowconfigure(0, minsize=previous_page_btn.winfo_reqheight())

        continents_button = ttk.Button(
            button_frame, 
            text='Continents', 
            image=self.continent_image, 
            style='ContinentButton.TButton',
            compound='top',
            command=self.next_page)
        continents_button.grid(row=0, column=0, padx=30)

        countries_button = ttk.Button(
            button_frame, 
            text='Countries', 
            image=self.country_image, 
            style='CountryButton.TButton',
            compound='top')
        countries_button.grid(row=0, column=1)

    def go_back(self):
        self.parent.deiconify()
        self.destroy()

    def next_page(self):
        self.withdraw()
        Continents(self.root, self)


