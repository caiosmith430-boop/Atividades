import csv
import time
import pyautogui

pyautogui.FAILSAFE = True

print("Iniciando o robô...")
time.sleep(3)  

print("Realizando o login...")

pyautogui.click(1200, 250, duration=1)
pyautogui.write("caio")

time.sleep(1.5)

pyautogui.click(1200, 290, duration=1)
pyautogui.write("123")

time.sleep(1.5)

pyautogui.click(1400, 340, duration=1)
pyautogui.press("enter")

print("Aguardando o sistema carregar...")
time.sleep(3)


print("Iniciando o cadastro dos produtos...")

with open("produtos.csv", "r", encoding="utf-8-sig") as arquivo:
    leitor = csv.DictReader(arquivo)
    for produto in leitor:
        time.sleep(1.5)
        pyautogui.click(167,279, duration=1)
        pyautogui.write(produto["codigo"])

        time.sleep(1.5)
        pyautogui.click(275,280,14,76 duration=1)
        pyautogui.write(produto["nome"])

        time.sleep(1.5)
        pyautogui.click(386,279, duration=1)
        pyautogui.write(produto["categoria"])

        time.sleep(1.5)
        pyautogui.click(498,282, duration=1)
        pyautogui.write(produto["preço"])

        time.sleep(1.5)
        pyautogui.click(607,280, duration=1)
        pyautogui.write(produto["quantidade"])

        time.sleep(1.5)
        pyautogui.click(390,696, duration=1)
        pyautogui.press("enter")

        time.sleep(1.5)

print("Cadastros realizados com sucesso!")