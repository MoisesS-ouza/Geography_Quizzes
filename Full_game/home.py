import tkinter as tk
from tkinter import ttk
from gamemode import Gamemode

class GeographyApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title('Geography Game Quiz')
        self.geometry('490x300')
        self.configure(bg='lightblue')

        self.blue_hover = '#6B7AC1'
        self.header_body = "#969EC7"
        self.buttons_body = "#777C92"
        self.button_icon = "#E7E7E7"
        self.game_image = tk.PhotoImage(file='images/pixil-frame-0.png')

        self.setup_styles()
        self.create_widgets()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        style.configure('Main.TButton', font=('Verdana', 17, 'bold'))

        style.configure('Header.TLabel', background=self.header_body)

        style.configure('Header.TFrame', background=self.header_body)

        style.configure('Button.TFrame', background=self.buttons_body)

        style.configure('Main.TButton', background=self.button_icon)

        style.map('Main.TButton',
                  background=[('active', self.blue_hover)])

    def create_widgets(self):
        # Screen Frames
        header = ttk.Frame(self, padding=15, style='Header.TFrame')
        header.grid(row=0, column=0)

        btn_frame = ttk.Frame(self, padding=10, style='Button.TFrame')
        btn_frame.grid(row=1, column=0, pady=15)

        # Game Title
        self.title_label = ttk.Label(header, text='Geography Quiz \nGame', font=('Verdana', 23, 'bold'), justify='center', style='Header.TLabel', padding=22)
        self.title_label.grid(row=0, column=1)

        # Game Image
        self.image_label = ttk.Label(header, image=self.game_image, style='Header.TLabel')
        self.image_label.grid(row=0, column=0)

        # Game Buttons
        self.play_btn = ttk.Button(btn_frame, text='Play', style='Main.TButton', command=self.gamemode_window)
        self.play_btn.grid(row=1, column=1)

        self.quit_btn = ttk.Button(btn_frame, text='Quit', style='Main.TButton', command=self.quit)
        self.quit_btn.grid(row=2, column=1, pady=(10, 0))

    def back_to_first(self):
        for child in list(self.winfo_children()):
            if isinstance(child, tk.Toplevel):
                child.destroy()
        self.deiconify()

    def quit(self):
        self.destroy()

    def gamemode_window(self):
        self.withdraw()
        Gamemode(self, self)


geography_quiz = GeographyApp()
geography_quiz.mainloop()