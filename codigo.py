# Passo 1: Entrar no sistema
# Passo 2: Fazer login
# Passo 3: Abrir base de dados
# Passo 4: Cadastrar um produto
# Passo 5: Repetir passo 4 até acabar a lista de produtos

# Instalação da biblioteca pyautogui (permite o controle do mouse e teclado)
# python -m pip install pyautogui

import pyautogui
import time
import pandas as pd

pyautogui.PAUSE = 1

# Passo 1: Entrar no Sistema: https://dlp.hashtagtreinamentos.com/python/intensivao/login
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# Fazer uma pausa maior pro site carregar
time.sleep(2)

# Passo 2: Fazer login
# Clicar no campo de email:
pyautogui.click(x=644, y=475)
# Escrever o seu email:
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")

pyautogui.press("tab")
pyautogui.press("enter")

# Fazer uma pausa maior para o site carregar
time.sleep(4)
pyautogui.click(x=1170, y=454)

# Passo 3: Abrir base de dados
# python -m pip install pandas openpyxl

tabela = pd.read_csv("produtos.csv")
print(tabela)

# Passo 4: Cadastrar um produto
for linha in tabela.index:
    # clicar no campo de código
    # IMPORTANTE: Atualize o x e y abaixo com a posição correta do campo Código na sua tela
    pyautogui.click(x=633, y=344)
    # pegar da tabela o valor do campo que a gente quer preencher
    codigo = tabela.loc[linha, "codigo"]
    # preencher o campo
    pyautogui.write(str(codigo))
    # passar para o proximo campo
    pyautogui.press("tab")
    # preencher o campo
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)
    
    # dar scroll de tudo pra cima
    pyautogui.scroll(5000)
    time.sleep(0.5) # Pausa para garantir que o scroll terminou antes de clicar novamente
   
    # Passo 5: Repetir passo 4 até acabar a lista de produtos
