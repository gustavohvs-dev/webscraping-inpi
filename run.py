import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
from urllib.parse import urljoin
import time

# ---------- Configurações gerais --------------
cnpj = "17217985000104"
debug_mode = 1

# ---------- Configurações do Selenium ----------
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-notifications")
chrome_options.add_argument("--disable-infobars")
chrome_options.add_argument("--headless=new")  # remover se quiser ver o browser
service = Service()  # você pode colocar o caminho do chromedriver se necessário

driver = webdriver.Chrome(service=service, options=chrome_options)
wait = WebDriverWait(driver, 15)

# ---------- abrir página inicial ----------
base_url = "https://busca.inpi.gov.br/pePI/"
driver.get(base_url)

#### Navegando para a página Login Controller

try:
    # espera até que o link esteja presente e clicável
    link_continuar = wait.until(
        EC.element_to_be_clickable((By.XPATH, '//a[@href="/pePI/servlet/LoginController?action=login"]'))
    )
    link_continuar.click()
    print("Clique realizado com sucesso!")
    
except TimeoutException:
    print("O link 'Continuar...' não apareceu a tempo.")
    sys.exit(1)

# clicar no link
link_continuar.click()
time.sleep(1)  # curto delay para a nova aba abrir

# pegar todas as janelas/abas abertas
abas = driver.window_handles

# mudar para a última aba aberta (geralmente é a nova)
driver.switch_to.window(abas[-1])

print("URL atual na nova aba:", driver.current_url)

#### Escolhendo opção "PATENTE"

try:
    # esperar até que o <area> específico esteja presente no DOM
    area_patente = wait.until(
        EC.presence_of_element_located((By.XPATH, '//area[@href="/pePI/jsp/patentes/PatenteSearchBasico.jsp"]'))
    )

    # clicar via JavaScript para garantir que funcione
    driver.execute_script("arguments[0].click();", area_patente)
    print("Clique na área de 'Patente' realizado com sucesso!")

    # esperar a página carregar (ou algum elemento específico aparecer)
    time.sleep(2)  # opcional, ou usar WebDriverWait

    # pegar a URL da página após o clique
    print("URL atual:", driver.current_url)

except TimeoutException:
    print("A <area> de Patente não apareceu a tempo.")

#### Selecionando opção "Pesquisa Avançada"

try:
    # espera até que o link "Pesquisa Avançada" específico esteja presente
    link_avancada = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, '//a[@href="/pePI/jsp/patentes/PatenteSearchAvancado.jsp"]')
        )
    )

    # clicar via JavaScript para garantir que funcione
    driver.execute_script("arguments[0].click();", link_avancada)
    print("Clique em 'Pesquisa Avançada' realizado com sucesso!")

    # esperar a página carregar completamente (ou algum elemento específico aparecer)
    time.sleep(2)  # opcional, mas útil

    # pegar a URL da página após o clique
    print("URL atual:", driver.current_url)

except TimeoutException:
    print("O link 'Pesquisa Avançada' não apareceu a tempo.")


#### Clicando no botão "Depositante/Titular/Inventor"

try:
    # espera até que o botão específico esteja presente e clicável
    botao_depositante = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, '//button[contains(text(),"Depositante/Titular/Inventor")]')
        )
    )

    # clicar no botão
    botao_depositante.click()
    print("Clique no botão 'Depositante/Titular/Inventor' realizado com sucesso!")

except TimeoutException:
    print("O botão 'Depositante/Titular/Inventor' não apareceu a tempo.")

# esperar 2 segundos para o formulário abrir
time.sleep(2)

#### Preencha o campo de CNPJ

try:
    # localizar o input pelo name
    input_cpf = wait.until(
        EC.presence_of_element_located((By.NAME, "CpfCnpjDepositante"))
    )

    # preencher o input
    input_cpf.clear()  # limpa qualquer valor pré-existente
    input_cpf.send_keys(cnpj)
    print("Input 'CpfCnpjDepositante' preenchido com sucesso!")

except TimeoutException:
    print("O input 'CpfCnpjDepositante' não apareceu a tempo.")

#### Enviar formulário

try:
    # localizar o botão pelo name
    botao_pesquisar = wait.until(
        EC.element_to_be_clickable((By.NAME, "botao"))
    )

    # validar se o value é realmente " pesquisar » "
    if botao_pesquisar.get_attribute("value").strip() == "pesquisar »":
        botao_pesquisar.click()
        print("Clique no botão 'Pesquisar' realizado com sucesso!")

         # esperar a página carregar completamente (ou algum elemento específico aparecer)
        time.sleep(2)

        # pegar a URL da página após o clique
        print("URL atual:", driver.current_url)

    else:
        print("O botão encontrado não é o 'Pesquisar'.")

except TimeoutException:
    print("O botão 'Pesquisar' não apareceu a tempo.")


##### Procurando tabela

try:
    # espera até que o tbody esteja presente
    tbody = wait.until(
        EC.presence_of_element_located((By.ID, "tituloContext"))
    )
    print("O elemento <tbody id='tituloContext'> existe na página!")

except TimeoutException:
    print("O elemento <tbody id='tituloContext'> não foi encontrado na página.")

#### Percorrendo páginas e tabelas

# lista para armazenar resultados
resultados = []

repeat = 1

while(repeat == 1):

    try:
        # esperar tbody estar presente
        tbody = wait.until(EC.presence_of_element_located((By.ID, "tituloContext")))

        # pegar todos os elementos <tr> dentro do tbody
        linhas = tbody.find_elements(By.TAG_NAME, "tr")

        for linha in linhas:
            # dentro de cada linha, procurar <a>
            links = linha.find_elements(By.TAG_NAME, "a")
            for link in links:
                texto = link.text
                href = link.get_attribute("href")
                resultados.append({"texto": texto, "href": href})

        # exibir o array
        #print(resultados)

        # exibir a quantidade de resultados
        print("Quantidade de resultados encontrados:", len(resultados))

    except TimeoutException:
        print("O elemento <tbody id='tituloContext'> não foi encontrado.")
        repeat = 0

    try:
        # procurar o link que contém o texto "Próxima"
        proxima = driver.find_elements(By.XPATH, '//a[contains(text(),"Próxima")]')

        if proxima:
            # clicar no link
            proxima[0].click()
            print("Clique no link 'Próxima' realizado com sucesso!")

            # esperar a página carregar completamente (ou algum elemento específico aparecer)
            time.sleep(2)

            # pegar a URL da página após o clique
            print("URL atual:", driver.current_url)

            if debug_mode == 1:
                repeat = 0
        else:
            print("O link 'Próxima' não foi encontrado.")
            repeat = 0

    except Exception as e:
        print("Erro ao tentar clicar no link 'Próxima':", e)
        repeat = 0

#### Gerar arquivo TXT com todos os links de todas as páginas da tabela

# nome do arquivo
arquivo = "resultados.txt"

# abrir arquivo para escrita
with open(arquivo, "w", encoding="utf-8") as f:
    for item in resultados:
        linha = f"{item['texto']}<URL:>{item['href']}\n"
        f.write(linha)

print(f"Arquivo '{arquivo}' gerado com sucesso! Total de resultados: {len(resultados)}")