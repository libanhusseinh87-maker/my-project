#Python3
from tkinter import *    

master = Tk()

#------- function----------------------------------------------------
def calculate_score_team1():
   global v
   raw_data = 0.65 * (float(fgp_team1.get()) / 50.0) + 0.64 * (float(three_point_team1.get()) / 35.0) + 0.53 * (float(three_point_made_team1.get()) / 120.0) + 0.43 * (float(atr_team1.get()) / 1.6)
   print ('raw_data', raw_data)
   v.set("Score = " + str(int(raw_data * 100.0 / 1.9)))

#-------------declare lables and entries----------------------------
Label(master, text="Team 1").grid(row=0)
Label(master, text="Field Goal %").grid(row=1)
Label(master, text="3 Point %").grid(row=2)
Label(master, text="3 Point Made").grid(row=3)
Label(master, text="Assist to Turnover Ratio").grid(row=4)

v = StringVar()  #this is a variable for the Label that will display the score
v.set("Score =          ")
Label(master, textvariable=v).grid(row=2, column=3)
b = Button(master, text="Calculate Score", command=calculate_score_team1)

#-------------variables for the Entry boxes--------------------
team1 = Entry(master)
fgp_team1 = Entry(master)
three_point_team1 = Entry(master)
three_point_made_team1 = Entry(master)
atr_team1 = Entry(master)
#score_team1 = Entry(master)

#----------layout for the widgets--------------------------
team1.grid(row=0, column=1)
fgp_team1.grid(row=1, column=1)
three_point_team1.grid(row=2, column=1)
three_point_made_team1.grid(row=3, column=1)
atr_team1.grid(row=4, column=1)
#score_team1.grid(row = 3, column = 3)
b.grid(row=6, column =0)

mainloop()
