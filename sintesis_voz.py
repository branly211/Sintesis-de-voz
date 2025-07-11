import requests
import pyttsx3

engine = pyttsx3.init()

def voz(texto):
    print(f"🗣️ {texto}")
    engine.say(texto)
    engine.runAndWait()
    
def clima(city):
    url = f"https://wttr.in/{city}?format=%c+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"El clima en {city} es: {response.text.strip()}"
    else:
        return "No se pudo obtener el clima. Verifica la ciudad. Vamos, ánimo bro."



#introducion

#opcional
#voz("Hola como estas soy asistente deL clima introduce el clima que quieres ver .")

#Nose poque cuando colo la introducion de voz introduce pero despues no menciona lo demas 
#como lo de arriba el clima en {city} es : . no lo menciona pero si quito la introducion si lo menciona
#Por esa rason lo puse opcional

city = input("Introduce el nombre de la ciudad: ")


mensaje_clima = clima(city)
voz(mensaje_clima)
