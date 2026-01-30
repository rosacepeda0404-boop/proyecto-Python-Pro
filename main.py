meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "OMG":"cuando una accion es asombroso o impresionante",
            "NPC":"se usa para describir un personaje",
            "WTF":"que esta confundido",}

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    print("el significado es ",meme_dict[word]  )
else:
   print("esa palabra no se encontro")
