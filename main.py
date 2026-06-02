meme_dicc = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso, que da vergüenza ajena.",
            "LOL": "Una respuesta común a algo gracioso.",
            "SYBAU": "Una abreviación utilizada para callar a alguien de manera burda.",
            "LMAO": "Similar a 'LOL', pero más exagerado.",
            "BRUH": "Una expresión para expresar decepción o resignación.",
            "ROFL": "Una respuesta graciosa a una broma.",
            "SHEESH": "Una ligera desaprobación, similar a 'BRUH'.",
            "CREEPY": "Algo aterrador o siniestro.",
            "AGGRO": "Un estado de agresividad o enojo.",
            "HUZZ": "Una manera un poco burda para decir un grupo de mujeres.",
            "XD": "Es un emoji utilizado para expresar risa.",
            }
palabrita = input("Escriba alguna palabra que no entiendas (¡pero con mayúsculas eh!)")

if palabrita in meme_dict.keys():
    print(meme_dict[palabrita])
else:
    print("Emh... No tenemos la definición de esa palabra o la escribiste en minúsculas.")
