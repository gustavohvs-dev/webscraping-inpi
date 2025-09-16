# webscraping-inpi

Esse web crawler busca patentes no site do INPI com base em um CNPJ informado.

## Instalação

Instale o Python 3 no seu computador.

Instale as bibliotecas abaixo:

pip install requests
pip install pandas
pip install bs4
pip install openpyxl
C:/Python312/python.exe -m pip install selenium

## Configurações

No arquivo run.py preencha as configurações gerais com cnpj que vc quiser.

O debug_mode serve pra vc fazer testes rápidos, se tiver marcado como 1, você vai ter apenas 20 resultados, se tiver como 0, o script vai buscar todas as patentes do CNPJ, se forem muitas vai demorar um bucadim bom.

---------- Configurações gerais --------------
cnpj = "17217985000104"
debug_mode = 1

## Resultados

O resultado é gerado em um arquivo texto na raiz do projeto, nele contém o ID do pedido e a URL.

Utilize as URLs para dar sequência no script e coletar os dados desejados.

TMJ.
