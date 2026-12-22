import tkinter as tk
from tkinter import ttk

class RegionSelector(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title('Continents')
        self.geometry('1000x400')
        self.configure(bg='lightblue')

        self.blue_hover = '#6B7AC1'
        self.header_body = "#969EC7"
        self.buttons_body = "#777C92"
        self.button_icon = "#E7E7E7"

        self.north_america = tk.PhotoImage(file='images/North-america.png')
        self.caribbean = tk.PhotoImage(file='images/The-Caribbean.gif')
        self.south_america = tk.PhotoImage(file='images/South_America.png')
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
        
        style.configure('Southamerica.TButton', padding=(5, 20), background=self.button_icon, font=('Verdana', 16, 'bold'))

        style.configure('Thecaribbean.TButton', padding=(5, 51), background=self.button_icon, font=('Verdana', 16, 'bold'))

        style.configure('Northamerica.TButton', padding=(5, 12), background=self.button_icon, font=('Verdana', 16, 'bold'))

    def create_widgets(self):
        header = ttk.Frame(self, padding=15, style='Selection.TFrame')
        header.grid(row=0, column=0, pady=10, sticky='ew')
        header.grid_columnconfigure(0, weight=1)
        
        button_frame = ttk.Frame(self, padding=15, style='Button.TFrame')
        button_frame.grid(row=1, column=0)
                
        selection_label = ttk.Label(header, text='Select the part of america you want to play on:', font=('Verdana', 23, 'bold'), anchor='center', style='Selection.TLabel')
        selection_label.grid(row=0, column=0, sticky='ew')

        previous_page_btn = ttk.Button(header, image=self.previous_btn_image, style='Previouspagebtn.TButton', command=self.go_back)
        previous_page_btn.place(relx=0.0, rely=0.5, x=10, anchor='w')
        header.grid_rowconfigure(0, minsize=previous_page_btn.winfo_reqheight())

        south_america_button = ttk.Button(
            button_frame, 
            text='South america', 
            image=self.south_america, 
            style='Southamerica.TButton',
            compound='top')
        south_america_button.grid(row=0, column=0, padx=10)

        the_caribbean_button = ttk.Button(
            button_frame, 
            text='The Caribbean', 
            image=self.caribbean, 
            style='Thecaribbean.TButton',
            compound='top')
        the_caribbean_button.grid(row=0, column=1, padx=10)

        north_america_button = ttk.Button(
            button_frame, 
            text='North America \n(excluding \nThe Caribbean)', 
            image=self.north_america, 
            style='Northamerica.TButton',
            compound='top')
        north_america_button.grid(row=0, column=2, padx=10)

    def go_back(self):
        self.parent.deiconify()
        self.destroy()