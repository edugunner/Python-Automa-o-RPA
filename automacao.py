from operator import truediv

import pyautogui
import time




def abrir_navegador():
    time.sleep(1)
    pyautogui.press('win')
    time.sleep(1)
    pyautogui.write('opera')
    time.sleep(1)
    pyautogui.press('enter')
    time.sleep(3)


def abrir_site(url):
    pyautogui.click(541, 58)
    time.sleep(1)
    pyautogui.write("http://the-internet.herokuapp.com/login")
    time.sleep(0.5)
    pyautogui.press('enter')
    time.sleep(3)


def fazer_login(username, password):
    pyautogui.click(551, 361)
    time.sleep(0.5)
    pyautogui.write(username)
    pyautogui.press('tab')
    time.sleep(0.5)
    pyautogui.write(password)
    pyautogui.press('enter')
    time.sleep(3)


def fazer_logout():
    pyautogui.click(562, 340)
    time.sleep(0.5)
    pyautogui.press('enter')


def verificar_login():
    if pyautogui.locateCenterOnScreen("login-successfully.png") is not None:
        return truediv
    time.sleep(3)
    return truediv


if __name__ == '__main__':
    abrir_navegador()
    abrir_site("http://the-internet.herokuapp.com/login")
    fazer_login("tomsmith", "SuperSecretPassword!")

    if verificar_login():
        fazer_logout()
    else:
        print("Falha no login!")
