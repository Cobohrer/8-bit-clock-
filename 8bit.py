import numpy as np 
import tkinter as tk
from tkinter import *
from tkinter import ttk
from datetime import datetime

root = tk.Tk()

time = datetime.now().replace(microsecond=0).time()
Display = tk.Label(root, text= time.isoformat())
Display.grid()

def update_time():

    current_time = Display["text"]

    current_time = datetime.now().replace(microsecond=0).time()

    Display["text"] = current_time

    root.after(1000, update_time)


root.after(1, update_time())
root.mainloop()

