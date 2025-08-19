import time
import pyautogui
from tkinter import Tk
import pandas as pd

filename = "7.4. Solution Less than 2 km no ret.xlsm"
df = pd.read_excel(filename)

origin = df["origin"]
destination = df["dest"]

def get_link(coords):
    pyautogui.moveTo(205, 216, duration=0.1)
    time.sleep(0.1)
    pyautogui.click()
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.1)
    r = Tk()
    time.sleep(0.1)
    r.withdraw()
    time.sleep(0.1)
    r.clipboard_clear()
    time.sleep(0.1)
    r.clipboard_append(coords[0])
    time.sleep(0.1)
    r.update()
    time.sleep(0.5)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.1)
    pyautogui.moveTo(144, 269, duration=0.1)
    time.sleep(0.1)
    pyautogui.click()
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'a')
    time.sleep(0.1)
    r.withdraw()
    time.sleep(0.1)
    r.clipboard_clear()
    time.sleep(0.1)
    r.clipboard_append(coords[1])
    time.sleep(0.5)
    #r.update()
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.1)
    pyautogui.hotkey('enter')


    time.sleep(2)
    pyautogui.click(307,440)
    time.sleep(0.5)
    #pyautogui.hotkey('ctrl', 'a')
    #time.sleep(0.1)
    #pyautogui.hotkey('ctrl', 'c')
    #time.sleep(0.1)
    r = Tk()
    time.sleep(0.1)
    r.update()
    time.sleep(0.1)
    c = r.clipboard_get()
    time.sleep(0.1)
    #r.clipboard_clear()
    r.update()
    time.sleep(0.1)
    print(c)
    return c

new_links = []
for coord in zip(origin, destination):
    if coord[0] == "orig/dest" or coord[1] == "orig/dest":
        continue
    new_links.append(get_link(coord))
print(new_links)
new_links = pd.DataFrame(new_links)
new_links.to_excel('new links.xlsx')