import time
import pyautogui
from tkinter import Tk
import pandas as pd

filename = "new links.xlsx"
df = pd.read_excel(filename, index_col=0)
links = df[0]
start = 0


def download(link):
    pyautogui.moveTo(561, 823)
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
    r.clipboard_append(link)
    time.sleep(0.1)
    r.update()
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.1)
    pyautogui.moveTo(790, 623)
    time.sleep(0.1)
    pyautogui.click()

    time.sleep(3.5)

    pyautogui.moveTo(263, 457)
    time.sleep(0.1)
    pyautogui.click()

    time.sleep(1.3)

    pyautogui.moveTo(21, 64)
    time.sleep(0.1)
    pyautogui.click()

for index, link in enumerate(links[start:]):
    print(index + start)
    download(link)
