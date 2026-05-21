import requests
import pandas as pd
import os
import time
from key import api_key

while (True):
    try:
        if os.path.exists("dataset.csv"):
            if os.path.getsize("dataset.csv") == 0:
                comparador = ['cidade', 'estado', 'horario', 'data',
                            'clima', 'temperatura', 'umidade', 'pressao_at',
                            'cob_nuvens', 'vel_vento', 'precip_chuva_mm',
                            'chance_chuva', 'ponto_orvalho', 'uv', 'rajada_vento_kmh',
                            'condicao_clim', 'score']
                cbc = pd.DataFrame(columns=comparador)
                cbc.to_csv("dataset.csv", mode="w", index=False)
            elif os.path.getsize("dataset.csv") > 0:
                indicador = pd.read_csv("dataset.csv", nrows=0)
                comparador = ['cidade', 'estado', 'horario', 'data',
                            'clima', 'temperatura', 'umidade', 'pressao_at',
                            'cob_nuvens', 'vel_vento', 'precip_chuva_mm',
                            'chance_chuva', 'ponto_orvalho', 'uv', 'rajada_vento_kmh',
                            'condicao_clim', 'score']
                if list(indicador.columns) == comparador:
                    pass
                else:
                    cbc = pd.DataFrame(columns=comparador)
                    cbc.to_csv("dataset.csv", mode="w", index=False)
        else:
            pass

        city = str("")
        for ind in range(0, 7):
            if ind == 0:
                city = "recife pernambuco"
            elif ind == 1:
                city = "caruaru pernambuco"
            elif ind == 2:
                city = "arcoverde pernambuco"
            elif ind == 3:
                city = "serra talhada pernambuco"
            elif ind == 4:
                city = "salgueiro pernambuco"
            elif ind == 5:
                city = "ouricuri pernambuco"
            elif ind == 6:
                city = "petrolina pernambuco"
            else:
                print("Looping Error!")
                pass

            api_key = api_key
            url = "http://api.weatherapi.com/v1/current.json"

            paramters = {
                "key": api_key,
                "q": city,
                "lang": "pt",
                "tz_id": "America/Sao_Paulo"
            }
            response = requests.get(url, params=paramters)
            if response.status_code == 200:
                data = response.json()
                #informations
                name = data["location"]["name"] #nome da cidade
                state = data["location"]["region"] #estado
                time_local = data["location"]["localtime"][11:16] #horário
                date = data['current']["last_updated"][:10] #data último atualização
                climate = data["current"]["condition"]["text"] #descrição do clima
                temp = data["current"]["temp_c"] #temperatura em celsius
                humidity = float(data["current"]["humidity"]) #humidade do ar (%)
                pressure_mb = float(data["current"]["pressure_mb"]) #pressão atmosférica
                cloud = float(data["current"]["cloud"]) #porcentagem cobertura nuvens (%)
                wind_kph = data["current"]["wind_kph"] #velocidade vento km/h
                precip_mm = float(data["current"]["precip_mm"]) #quantidade precipitação chuva em mm
                chance_of_rain = data["current"]["chance_of_rain"] #chance de chuva (%)
                dewpoint_c = float(data["current"]["dewpoint_c"]) #ponto de orvalho em celsius
                uv = data["current"]["uv"] #índice UV
                gust_kph = data["current"]["gust_kph"] #velocidade rajadas de vento km/h
                condition = data["current"]["condition"]["code"] #codigo numerico condição climatica

                score = 0
                score += humidity * 0.4
                score += cloud * 0.3
                score += precip_mm * 2
                score += dewpoint_c * 0.2
                score -= (pressure_mb - 1025) * 0.05
                #score formulat = (humidity * 0.4) + (cloud * 0.3) + (precip_mm * 2) + (dewpoint_c * 0.2) - ((pressure_mb - 1025) * 0.05)           
                
                #save in dataset
                dados = {
                    "cidade" : [name],
                    "estado" : [state],
                    "horario" : [time_local],
                    "data" : [date],
                    "clima" : [climate],
                    "temperatura" : [temp],
                    "umidade" : [humidity],
                    "pressao_at" : [pressure_mb],
                    "cob_nuvens" : [cloud],
                    "vel_vento" : [wind_kph],
                    "precip_chuva_mm" : [precip_mm],
                    "chance_chuva" : [chance_of_rain],
                    "ponto_orvalho" : [dewpoint_c],
                    "uv" : [uv],
                    "rajada_vento_kmh" : [gust_kph],
                    "condicao_clim" : [condition],
                    "score" : [f"{score:.2f}"],
                }

                df = pd.DataFrame(dados)
                df.to_csv("dataset.csv", mode="a", header=not os.path.exists("dataset.csv"),index=False) #só vai colocar o cabeçalho se for a primeira vez rodando o arquivo
                #df.to_csv("dataset.csv", mode="a",index=False) #index false não salva os índices automaticos do pandas
                #tabela = pd.read_csv("dataset.csv") #ler todo arquivo csv e armazena na variável
                
                if ind == 0:
                    print("==============================================SESSION LOG STARTED======================================================\n\n")
                elif ind < 5:
                    print("=========================NEW LOG SAVED=========================\n\n")
                    time.sleep(0.8)
                    print(df)
                elif ind == 6:
                    print("=========================NEW LOG SAVED=========================\n\n")
                    print(df)
                    print("\n============================================SESSION LOG FINISHED====================================================\n\n")

            elif response.status_code == 400:
                print(f"Error code: {response.status_code}, City not found or you didint write the name of a any city")
            else:
                print(f"Request error, code: {response.status_code}")

    except Exception as error:
        print(f"System error, code infor: {error}")
    time.sleep(60)