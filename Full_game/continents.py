import tkinter as tk
from tkinter import ttk
from america_region_selector import RegionSelector
from europe_game import EuropeGame
from asia_game import AsiaGame
from africa_game import AfricaGame

class Continents(tk.Toplevel):
    def __init__(self, root, parent):
        super().__init__(parent)
        self.root = root
        self.parent = parent
        self.title('Continents')
        self.geometry('1000x400')
        self.configure(bg='lightblue')

        self.blue_hover = '#6B7AC1'
        self.header_body = "#969EC7"
        self.buttons_body = "#777C92"
        self.button_icon = "#E7E7E7"

        self.america = tk.PhotoImage(file='images/America.png')
        self.europe = tk.PhotoImage(file='images/Europe.png')
        self.asia = tk.PhotoImage(file='images/Asia.png')
        self.africa = tk.PhotoImage(file='images/AfricanUnion-map.png')
        self.oceania = tk.PhotoImage(file='images/Oceania.png')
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
        
        style.configure('America.TButton', padding=(5, 20), background=self.button_icon, font=('Verdana', 16, 'bold'))

        style.configure('Europe.TButton', padding=(5, 40), background=self.button_icon, font=('Verdana', 16, 'bold'))

        style.configure('Asia.TButton', padding=(5, 40), background=self.button_icon, font=('Verdana', 16, 'bold'))

        style.configure('Africa.TButton', padding=(5, 26), background=self.button_icon, font=('Verdana', 16, 'bold'))

        style.configure('Oceania.TButton', padding=(5, 42), background=self.button_icon, font=('Verdana', 16, 'bold'))

    def create_widgets(self):
        header = ttk.Frame(self, padding=15, style='Selection.TFrame')
        header.grid(row=0, column=0, pady=10, sticky='ew')
        header.grid_columnconfigure(0, weight=1)
        
        button_frame = ttk.Frame(self, padding=15, style='Button.TFrame')
        button_frame.grid(row=1, column=0)
                
        selection_label = ttk.Label(header, text='Select the continent you want to play on:', font=('Verdana', 23, 'bold'), anchor='center', style='Selection.TLabel')
        selection_label.grid(row=0, column=0, sticky='ew')

        previous_page_btn = ttk.Button(header, image=self.previous_btn_image, style='Previouspagebtn.TButton', command=self.go_back)
        previous_page_btn.place(relx=0.0, rely=0.5, x=10, anchor='w')
        header.grid_rowconfigure(0, minsize=previous_page_btn.winfo_reqheight())

        america_button = ttk.Button(
            button_frame, 
            text='America', 
            image=self.america, 
            style='America.TButton',
            compound='top',
            command=self.america_tab)
        america_button.grid(row=0, column=0, padx=5)

        europe_button = ttk.Button(
            button_frame, 
            text='Europe', 
            image=self.europe, 
            style='Europe.TButton',
            compound='top',
            command=self.europe_game)
        europe_button.grid(row=0, column=1, padx=5)

        asia_button = ttk.Button(
            button_frame, 
            text='Asia', 
            image=self.asia, 
            style='Asia.TButton',
            compound='top',
            command=self.asia_game)
        asia_button.grid(row=0, column=2, padx=5)

        africa_button = ttk.Button(
            button_frame, 
            text='Africa', 
            image=self.africa, 
            style='Africa.TButton',
            compound='top',
            command=self.africa_game)
        africa_button.grid(row=0, column=3, padx=5)

        oceania_button = ttk.Button(
            button_frame, 
            text='Oceania', 
            image=self.oceania, 
            style='Oceania.TButton',
            compound='top')
        oceania_button.grid(row=0, column=4, padx=5)

    def go_back(self):
        self.parent.deiconify()
        self.destroy()

    def america_tab(self):
        self.withdraw()
        RegionSelector(self)

    def europe_game(self):
        self.withdraw()
        EuropeGame(self.root, self)

    def asia_game(self):
        self.withdraw()
        AsiaGame(self.root, self)

    def africa_game(self):
        self.withdraw()
        AfricaGame(self.root, self)