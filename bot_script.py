import pyautogui
import pandas as pd

pyautogui.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pyautogui.press("win")
pyautogui.write("Edge")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
pyautogui.sleep(3)
pyautogui.click(x=751, y=459)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.click(x=747, y=587)
pyautogui.write("Hashtag@1234")
pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.sleep(5)

tabela = pd.read_csv("Produtos.csv")
print(tabela)

for linha in tabela.index:

    
    pyautogui.click(x=825, y=314)

    condigo = str(tabela.loc[linha, "Código"])
    pyautogui.write(condigo)
    pyautogui.press("tab")

    marcq = str(tabela.loc[linha, "Marca"])
    pyautogui.write(marcq)
    pyautogui.press("tab")

    tipo = str(tabela.loc[linha, "Tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, "Categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write("preço")
    pyautogui.press("tab")

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write("custo")
    pyautogui.press("tab")

    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
     pyautogui.write(obs)
    pyautogui.press("tab")

    pyautogui.press("enter")

    pyautogui.scroll(5000)