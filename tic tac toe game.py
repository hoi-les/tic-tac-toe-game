from tkinter import *
import random


def next_turn(row, column):

    global player

    if tables[row][column]['text'] == "" and check_winner() is False:

        if player == players[0]:

            tables[row][column]['text'] = player

            if check_winner() is False:
                player = players[1]
                label.config(text=(players[1]+" turn"))

            elif check_winner() is True:
                label.config(text=(players[0]+" wins"))

            elif check_winner() == "Tie":
                label.config(text="Tie!")

        else:

            tables[row][column]['text'] = player

            if check_winner() is False:
                player = players[0]
                label.config(text=(players[0]+" turn"))

            elif check_winner() is True:
                label.config(text=(players[1]+" wins"))

            elif check_winner() == "Tie":
                label.config(text="Tie!")

def check_winner():

    for row in range(3):
        if tables[row][0]['text'] == tables[row][1]['text'] == tables[row][2]['text'] != "":
            tables[row][0].config(bg="green")
            tables[row][1].config(bg="green")
            tables[row][2].config(bg="green")
            return True

    for column in range(3):
        if tables[0][column]['text'] == tables[1][column]['text'] == tables[2][column]['text'] != "":
            tables[0][column].config(bg="green")
            tables[1][column].config(bg="green")
            tables[2][column].config(bg="green")
            return True

    if tables[0][0]['text'] == tables[1][1]['text'] == tables[2][2]['text'] != "":
        tables[0][0].config(bg="green")
        tables[1][1].config(bg="green")
        tables[2][2].config(bg="green")
        return True

    elif tables[0][2]['text'] == tables[1][1]['text'] == tables[2][0]['text'] != "":
        tables[0][2].config(bg="green")
        tables[1][1].config(bg="green")
        tables[2][0].config(bg="green")
        return True

    elif empty_spaces() is False:

        for row in range(3):
            for column in range(3):
                tables[row][column].config(bg="pink")
        return "Tie"

    else:
        return False


def empty_spaces():

    spaces = 9

    for row in range(3):
        for column in range(3):
            if tables[row][column]['text'] != "":
                spaces -= 1

    if spaces == 0:
        return False
    else:
        return True

def new_game():

    global player

    player = random.choice(players)

    label.config(text=player+" turn")

    for row in range(3):
        for column in range(3):
            tables[row][column].config(text="",bg="#F0F0F0")

window = Tk()
window.title("Tic-Tac-Toe")
players = ["x","o"]
player = random.choice(players)
tables = [[0,0,0],
          [0,0,0],
          [0,0,0]]



label = Label(text=player + " turn", font=('consolas',40))
label.pack(side="top")

reset_button = Button(text="restart", font=('consolas',20), command=new_game)
reset_button.pack(side="top")

frame = Frame(window)
frame.pack()

for row in range(3):
    for column in range(3):
        tables[row][column] = Button(frame, text="",font=('consolas',40), width=5, height=2,
                                     command= lambda row=row, column=column: next_turn(row,column))
        tables[row][column].grid(row=row,column=column)

window.mainloop()
