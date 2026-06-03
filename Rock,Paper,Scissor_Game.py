import tkinter as tk 
import random

root = tk.Tk()
root.geometry("350x400")
root.title("Rock, Paper, Scissor Game")

YOUS = 0
COMPS = 0

def handle_click(PLAYERV):

    global YOUS
    global COMPS
    
    COMPV = random.randint(1,3)
    if COMPV == 1:
        COMP = "ROCK"
    if COMPV == 2:
        COMP = "PAPER"
    if COMPV == 3:
        COMP = "SCISSOR"

    if PLAYERV == 1:
        PLAYER = "ROCK"
    if PLAYERV == 2:
        PLAYER = "PAPER"
    if PLAYERV == 3:
        PLAYER = "SCISSOR"

    if PLAYERV == COMPV:
        PLAYERT.config(text=f"PLAYER: {PLAYER}")
        COMPT.config(text=f"COMPUTER: {COMP}")
        RESULTW.config(text="ITS A TIE!!!")

    elif PLAYERV == 1 and COMPV == 2:
        PLAYERT.config(text=f"PLAYER: {PLAYER}")
        COMPT.config(text=f"COMPUTER: {COMP}")
        RESULTW.config(text="OHH!! COMPUTER WINS.")
        COMPS += 1
        COMPW.config(text=f"COMPUTER : {COMPS}")

    elif PLAYERV == 1 and COMPV == 3:
        PLAYERT.config(text=f"PLAYER: {PLAYER}")
        COMPT.config(text=f"COMPUTER: {COMP}")
        RESULTW.config(text="YAYY!! YOU WINS.")
        YOUS += 1
        YOUW.config(text=f"YOU : {YOUS}")
    
    elif PLAYERV == 2 and COMPV == 1:
        PLAYERT.config(text=f"PLAYER: {PLAYER}")
        COMPT.config(text=f"COMPUTER: {COMP}")
        RESULTW.config(text="YAYY!! YOU WINS.")
        YOUS += 1
        YOUW.config(text=f"YOU : {YOUS}")

    elif PLAYERV == 2 and COMPV == 3:
        PLAYERT.config(text=f"PLAYER: {PLAYER}")
        COMPT.config(text=f"COMPUTER: {COMP}")
        RESULTW.config(text="OHH!! COMPUTER WINS.")
        COMPS += 1
        COMPW.config(text=f"COMPUTER : {COMPS}")

    elif PLAYERV == 3 and COMPV == 1 :
        PLAYERT.config(text=f"PLAYER: {PLAYER}")
        COMPT.config(text=f"COMPUTER: {COMP}")
        RESULTW.config(text="OHH!! COMPUTER WINS.")
        COMPS += 1
        COMPW.config(text=f"COMPUTER : {COMPS}")

    elif PLAYERV == 3 and COMPV == 2:
        PLAYERT.config(text=f"PLAYER: {PLAYER}")
        COMPT.config(text=f"COMPUTER: {COMP}")
        RESULTW.config(text="YAYY!! YOU WINS.")
        YOUS += 1
        YOUW.config(text=f"YOU : {YOUS}")

    ROCK.config(state="disabled")
    PAPER.config(state="disabled")
    SCISSOR.config(state="disabled")


Game_title = tk.Label(text="Rock  Paper  Scissor", font="Arial, 20 bold")
Game_title.pack(pady=15)

TAG_FRAME = tk.Frame(root)
TAG_FRAME.pack(pady=10)

Player_TAG = tk.Label(TAG_FRAME, text="Player", font=("Arial", 14))
VS_TAG = tk.Label(TAG_FRAME, text="VS", font=("Arial", 14, "bold"))
Comp_TAG = tk.Label(TAG_FRAME, text="Computer", font=("Arial", 14))

Player_TAG.pack(side="left", padx=10)
VS_TAG.pack(side="left", padx=10)
Comp_TAG.pack(side="left", padx=10)

RESULT_FRAME = tk.Frame(root, bg="White")
RESULT_FRAME.pack()

RESULTW = tk.Label(RESULT_FRAME, text=" ", width=33, height=4, bg="White")
RESULTW.pack()

PLAYERT = tk.Label(RESULT_FRAME, bg="White")
COMPT = tk.Label(RESULT_FRAME, bg="White")

PLAYERT.pack(padx=10, side="left")
COMPT.pack(padx=10, side="right")

BUTTON_FRAME = tk.Frame(root)
BUTTON_FRAME.pack(pady=10)

ROCK = tk.Button(BUTTON_FRAME, text="ROCK", bg="#9b9b9b",fg="#ff9900",font="Arial, 11", command=lambda: handle_click(1))
PAPER = tk.Button(BUTTON_FRAME, text="PAPER", bg="#ffffff", fg="#ff9900", font="Arial, 11", command=lambda: handle_click(2))
SCISSOR = tk.Button(BUTTON_FRAME, text="SCISSOR", bg="#D6D6D6", fg="#ff9900", font="Arial, 11", command=lambda: handle_click(3))

ROCK.pack(padx=10, side="left")
PAPER.pack(padx=10, side="left")
SCISSOR.pack(padx=10 , side="left")

def RESETA():
    ROCK.config(state="normal")
    PAPER.config(state="normal")
    SCISSOR.config(state="normal")

    RESULTW.config(text=" ")
    COMPT.config(text=" ")
    PLAYERT.config(text=" ")

RESET = tk.Button(root, text="RESET", bg="Black", fg="RED", font="Arial, 11", command= RESETA)
RESET.pack(pady=20)

COUNTER_FRAME = tk.Frame(root)
COUNTER_FRAME.pack(pady=10)

YOUW = tk.Label(COUNTER_FRAME, text="YOU : 0")
COMPW = tk.Label(COUNTER_FRAME, text="COMPUTER : 0")

YOUW.pack(padx=10, side="left")
COMPW.pack(padx=10, side="right")

root.mainloop()