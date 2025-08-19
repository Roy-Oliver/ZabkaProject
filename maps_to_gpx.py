import time
import pyautogui
from tkinter import Tk
import pandas as pd

filename = "new links.xlsx"
df = pd.read_excel(filename, index_col=0)
links = df[0]
start = 0

def download(link):
    pyautogui.moveTo(372, 648)
    time.sleep(0.1)
    pyautogui.click()
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'a')
    r = Tk()
    time.sleep(0.1)
    r.withdraw()
    time.sleep(0.1)
    r.clipboard_clear()
    time.sleep(0.1)
    r.clipboard_append(link)
    time.sleep(0.1)
    r.update()
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.1)
    pyautogui.hotkey('enter')
    time.sleep(8.5)

for index, link in enumerate(links[start:]):
    print(index + start)
    download(link)

