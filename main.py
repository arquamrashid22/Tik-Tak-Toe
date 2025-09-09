import tkinter as tk
from tkinter import messagebox

# same sum function from your code
def sum(a, b, c):
    return a+b+c

# (GUI will display board instead of printing in console)
def printBoard(xState, zState):
    for i in range(9):
        if xState[i]:
            buttons[i].config(text="X", state="disabled")
        elif zState[i]:
            buttons[i].config(text="O", state="disabled")
        else:
            buttons[i].config(text="", state="normal")

# checkWin function same as your code
def checkWin(xState, zState):
    win = [[0,1,2], [3,4,5], [6,7,8], 
           [0,3,6], [1,4,7], [2,5,8], 
           [0,4,8], [2,4,6]]
    for pattern in win:
        if (sum(xState[pattern[0]],xState[pattern[1]],xState[pattern[2]]) == 3):
            messagebox.showinfo("Game Over", "X WON THE MATCH")
            resetGame()
            return 1
        if (sum(zState[pattern[0]],zState[pattern[1]],zState[pattern[2]]) == 3):
            messagebox.showinfo("Game Over", "O WON THE MATCH")
            resetGame()
            return 0
    return -1

# when button is clicked in GUI
def onClick(index):
    global turn
    if turn == 1:  # X's turn
        xState[index] = 1
    else:          # O's turn
        zState[index] = 1

    printBoard(xState, zState)   # update GUI
    cwin = checkWin(xState, zState)
    if cwin != -1:
        return
    turn = 1 - turn   # switch turn

# reset the board
def resetGame():
    global xState, zState, turn
    xState = [0]*9
    zState = [0]*9
    turn = 1
    printBoard(xState, zState)

# ------------------ MAIN PROGRAM ------------------

# initialize states
xState = [0,0,0,0,0,0,0,0,0]
zState = [0,0,0,0,0,0,0,0,0]
turn = 1  # 1 for X, 0 for O

# create GUI window
root = tk.Tk()
root.title("Tic Tac Toe")

# frame for 3x3 board
frame = tk.Frame(root)
frame.pack()

# create 9 buttons for the board
buttons = []
for i in range(9):
    btn = tk.Button(frame, text="", font=("Arial", 20), width=5, height=2,
                    command=lambda i=i: onClick(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

# restart button
reset_btn = tk.Button(root, text="Restart Game", font=("Arial", 12),
                      command=resetGame, bg="lightblue")
reset_btn.pack(pady=10)

# start game
root.mainloop()
