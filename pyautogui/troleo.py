from tkinter import Button
import pyautogui as pg   


while True:
    a=pg.confirm ( "eres gay",buttons=["si","no"])

    while a=="no":
        if a=="no":
         a=pg.confirm ( "Ya pero eres gay o no",buttons=["si","no"])
        

    if a =="si":
        break
