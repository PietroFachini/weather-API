import requests
import pprint
import os
from dotenv import load_dotenv

load_dotenv(override=True)

api_key = os.getenv("api_key")

current_link = "http://api.weatherapi.com/v1/current.json"

parameters = {
    "key": api_key,
    "q": "Garopaba",
    "lang":"pt"
}

resposta = requests.get(current_link, params=parameters)

if resposta.status_code == 200:
    dados_requisicao = resposta.json()
    pprint.pprint(dados_requisicao)
    temp = dados_requisicao['current']['temp_c']
    descricao = dados_requisicao['current']['condition']['text']

    print(temp)
    print(descricao)