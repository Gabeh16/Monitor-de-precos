from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time
from datetime import datetime

service = Service(r'C:\Users\gueib\PycharmProjects\Robos\chromedriver-win64\chromedriver.exe')
driver = webdriver.Chrome(service=service)

driver.get("https://www.amazon.com.br")
time.sleep(3)

# Buscar Produto

busca = driver.find_element(By.ID, 'twotabsearchtextbox')
busca.clear()
busca.send_keys('iphon')
busca.submit()

time.sleep(5)

nomes = driver.find_elements(By.CSS_SELECTOR, 'span.a-size-medium')
precos = driver.find_elements(By.CSS_SELECTOR, 'span.a-price-whole')

dados = []

for i in range(min(len(nomes), len(precos))):
    nome = nomes[i].text
    preco = precos[i].text

    dados.append({
        "nome": nome,
        "preco": preco,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    })

driver.quit()

df = pd.DataFrame(dados)
try:
    antigo = pd.read_csv('historico.csv')
    df_final = pd.concat([antigo, df]).drop_duplicates()
except:
    df_final = df

df_final.to_csv('historico.csv', index=False)