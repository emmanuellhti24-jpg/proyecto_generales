from fastapi import FastAPI

app = FastAPI() #crea el servidor

@app.get("/") #decorador, sirve para definir la ruta
@app.get("/home") #Cada función puede tener mas de una ruta
def inicio():
    return {"Saludo": "Hola"} #generamos la salida como un diccionario
