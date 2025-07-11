import requests
import pyttsx3


engine = pyttsx3.init()


def voz(texto):
    print(f"🗣️ {texto}")
    engine.say(texto)
    engine.runAndWait()
    

def clima(city):
    url =f"https://wttr.in/{city}?format=%c+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"El clima en {city} es: {response.text.strip()}"
    else:
         return "No se pudo obtener el clima. Verifica la ciudad."
    
    
city =input("Introduce el nombre de la ciudad:")

mensaje_clima = clima(city)
voz(mensaje_clima)

