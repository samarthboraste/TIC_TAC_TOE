import tkinter as tk
from tkinter import messagebox

def check_winner():
    global winner

    combos = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for combo in combos:
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
            
            buttons[combo[0]].config(bg="green")
            buttons[combo[1]].config(bg="green")
            buttons[combo[2]].config(bg="green")

            messagebox.showinfo("Tic Tac Toe", f"Player {buttons[combo[0]]['text']} Wins!")
            winner = True
            return

    if all(button["text"] != "" for button in buttons) and not winner:
        messagebox.showinfo("Tic Tac Toe", "It's a Draw!")
        winner = True


def button_click(index):
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player

        if current_player == "X":
            buttons[index].config(fg="red")
        else:
            buttons[index].config(fg="blue")

        check_winner()
        toggle_player()


def toggle_player():
    global current_player

    current_player = "O" if current_player == "X" else "X"
    label.config(text=f"Player {current_player}'s Turn")


root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("500x550")

buttons = []

# Create buttons
for i in range(9):
    button = tk.Button(
        root,
        text="",
        font=("Arial",40,"bold"),
        command=lambda i=i: button_click(i)
    )

    button.grid(row=i//3, column=i%3, sticky="nsew", padx=5, pady=5)
    buttons.append(button)

# Make rows and columns equal size
for i in range(3):
    root.grid_rowconfigure(i, weight=1)
    root.grid_columnconfigure(i, weight=1)

current_player = "X"
winner = False

label = tk.Label(root, text=f"Player {current_player}'s Turn", font=("Arial",24,"bold"))
label.grid(row=3, column=0, columnspan=3, pady=15)

root.mainloop()