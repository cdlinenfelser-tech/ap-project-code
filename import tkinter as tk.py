import tkinter as tk


window = tk.Tk()
window.title("Beginners Guild to Gainz" \
"Choose a muscle group")

def option_chosen(*args):
    choice = selected.get()

    if choice == "Chest":
        result.config(text="put all the exercises here")
    elif choice == "Back":
        result.config(text="put all the exercises here")
    elif choice == "Shoulders":
        result.config(text="put all the exercises here")
    elif choice == "Abs":
        result.config(text="put all the exercises here")
    elif choice == "Biceps":
        result.config(text="put all the exercises here")
    elif choice == "Triceps":
        result.config(text="put all the exercises here")

label = tk.Label(window, text="Beginners Guild to Gainz:")
label.pack()

options = ["Chest", "Back", "Shoulders", "Abs", "Biceps", "Triceps"]

selected = tk.StringVar()
selected.set("Choose a muscle group")
selected.trace_add("write", option_chosen)

dropdown = tk.OptionMenu(window, selected, *options)
dropdown.pack()

result = tk.Label(window, text="")
result.pack()

window.mainloop()