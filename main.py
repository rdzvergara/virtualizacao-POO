from fastapi import FastAPI, Query, requests, requests
import requests

app = FastAPI()

@app.get('/api/hello')
def hello_world():
    '''
    Endpoint de teste padrão.
    '''
    return {'Hello': 'World!'}


@app.get('/')
def start():
    '''
    Endpoint inicial.
    '''
    return {"Made by": "Rodrigo Vergara"}

@app.get('/api/restaurantes/')
def get_restaurantes(restaurante: str = Query(None)):
    '''
    Endpoint para obter os dados dos restaurantes. 
    Se o parâmetro 'restaurante' for fornecido, retorna apenas os dados do restaurante específico. 
    Caso contrário, retorna os dados de todos os restaurantes.
    '''
    url = "https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json"
    response = requests.get(url)

    if response.status_code == 200:
        dados = response.json()
        if restaurante is None:
            return {'Dados': dados}

        dados_restaurantes = []
        for item in dados:
            if item['Company'] == restaurante:
                dados_restaurantes.append({
                    "item": item['Item'],
                    "price": item['price'], 
                    "description": item['description']
                })
        return {'Restaurante': restaurante, 'Cardapio': dados_restaurantes}
    else:
        return {"Erro": f"Erro ao acessar a API: {response.status_code} - {response.text}" } 