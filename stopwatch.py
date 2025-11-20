from tkinter import *
import time

tk = Tk()
tk.geometry("500x500")
tk.title("Counter Stop Watch")
tk.config(background="blue")

running = False
hours = 0
minutes = 0
seconds = 0

def start():
    global running
    if not running:
        running = True
        update_time()

def stop():
    global running
    running = False

def update_time():
    global hours, minutes, seconds
    if running:
        seconds += 1
        if seconds == 60:
            seconds = 0
            minutes += 1
        if minutes == 60:
            minutes = 0
            hours += 1
        # Update entry boxes
        hour_entry.delete(0, END)
        minute_entry.delete(0, END)
        second_entry.delete(0, END)
        hour_entry.insert(0, f"{hours:02}")
        minute_entry.insert(0, f"{minutes:02}")
        second_entry.insert(0, f"{seconds:02}")
        tk.after(1000, update_time)

# --- Labels and Entries ---
Label(tk, text="Counter Stop Watch", bg="blue", fg="white", font=("Arial", 16, "bold")).place(x=150, y=50)

Label(tk, text="Hours", bg="blue", fg="white").place(x=80, y=150)
hour_entry = Entry(tk, width=5, justify="center")
hour_entry.place(x=130, y=150)

Label(tk, text="Minutes", bg="blue", fg="white").place(x=200, y=150)
minute_entry = Entry(tk, width=5, justify="center")
minute_entry.place(x=270, y=150)

Label(tk, text="Seconds", bg="blue", fg="white").place(x=340, y=150)
second_entry = Entry(tk, width=5, justify="center")
second_entry.place(x=410, y=150)

# --- Buttons ---
Button(tk, text="Start", command=start, bg="green", fg="white", width=10).place(x=150, y=250)
Button(tk, text="Stop", command=stop, bg="red", fg="white", width=10).place(x=280, y=250)

tk.mainloop()
