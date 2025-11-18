# Watched a YT tutorial for this
import tkinter as tk 
from tkinter import ttk 

    
class Calculator(tk.Tk): 
    def __init__(self):

        # main setup
        super().__init__()
        self.title('Calculator')
        self.geometry('600x400')

        # widget
        self.menu = Menu(self)
        self.create_grid()

        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        
        self.build_ui()


        

    # from a earlier version of this same project, pretty sure it was AI
    def create_grid(self):
        for r in range(6):      # however many rows 
            self.menu.rowconfigure(r, weight=1)


        for c in range(10):      # however many columns
            self.menu.columnconfigure(c, weight=1)
    
    def build_ui(self):
        # Label (top display), AI
        self.display = CalcLabel(
            parent=self.menu,
            text= "Default",
            row=3,
            col=8
        )

        # Dropdown menu, AI 
        self.mode = CalcDropdown(
            parent=self.menu,
            values=["Default", "Light Blue"],
            row=2,
            col=8,
            linked_label=self.display,
        )

        # First line was made by AI
        CalcButton(self.menu, text="0", row=5, col=0, colspan=2)
        CalcButton(self.menu, text=".", row=5, col=2, colspan=2)
        CalcButton(self.menu, text="↵", row=5, col=4, colspan=2)
        CalcButton(self.menu, text="+", row=5, col=6, colspan=2)
        CalcButton(self.menu, text="Expressions", row=5, col=8, colspan=2)

        CalcButton(self.menu, text="1", row=4, col=0, colspan=2)
        CalcButton(self.menu, text="2", row=4, col=2, colspan=2)
        CalcButton(self.menu, text="3", row=4, col=4, colspan=2)
        CalcButton(self.menu, text="-", row=4, col=6, colspan=2)

        CalcButton(self.menu, text="4", row=3, col=0, colspan=2)
        CalcButton(self.menu, text="5", row=3, col=2, colspan=2)
        CalcButton(self.menu, text="6", row=3, col=4, colspan=2)
        CalcButton(self.menu, text="×", row=3, col=6, colspan=2)

    
        CalcButton(self.menu, text="4", row=2, col=0, colspan=2)
        CalcButton(self.menu, text="5", row=2, col=2, colspan=2)
        CalcButton(self.menu, text="6", row=2, col=4, colspan=2)
        CalcButton(self.menu, text="×", row=2, col=6, colspan=2)
    
    
     # From the YT Video 
class Menu(ttk.Frame):
    def __init__(self, parent): 
        super().__init__(parent)
        self.grid(row=0, column=0, sticky="nsew")
    
    # Help with AI
class CalcButton:
    def __init__(self, parent, text, row, col, bg="lightgray", command=None, colspan=1):
        command = command or (lambda t=text: print(f"Pressed {t}"))

        self.button = tk.Button( 
            parent,
            text=text,
            bg=bg,
            command=command
        )

        self.button.grid(row=row, column=col, sticky='nsew', columnspan=colspan)
        
    def set_text(self, new_text): 
        self.button.config(text=new_text)
    def set_command(self, cmd): 
        self.button.config(command=cmd)

    # Helped with AI
class CalcLabel:
    def __init__(self, parent, text, row, col, font=("Arial", 12), bg="lightgray", colspan=2):
        self.label = tk.Label(
            parent,
            text=text,
            font=font,
            bg=bg
        )
        self.label.grid(row=row, column=col, sticky="nsew", columnspan=colspan)

    def set_text(self, new_text):
        self.label.config(text=new_text)

    # Helped with AI
class CalcDropdown:
    def __init__(self, parent, values, row, col, linked_label=None, default=None, colspan=2, bg="lightgray"):
        self.var = tk.StringVar(value=default or values[0])
        self.linked_label = linked_label

        self.dropdown = tk.OptionMenu(parent, self.var, *values)
        self.dropdown.config(bg=bg, font=(12))

        self.dropdown.grid(row=row, column=col, sticky="nsew", columnspan=colspan)

        if self.linked_label:
            self.var.trace_add("write", self.update_label)

    def update_label(self, *args):
        """Update the linked label whenever the OptionMenu selection changes"""
        self.linked_label.set_text(f"{self.var.get()}")


    
calc = Calculator()
calc.mainloop()