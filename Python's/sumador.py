import asyncio
from pyscript import document

#conectar los resultados para que se muestren en la pantalla
pantalla = document.getElementById("resultado")
pantalla.innerText = ""

#
recien_calculado = False
signos = ["+","-","*","/"]

#bucle de evento y operaciones
while True:
    accion = document.activeElement

    if accion is not None and accion.tagName == "BUTTON":
        if "tecla" in accion.className:
            if pantalla.innerText == "Error :(" or recien_calculado:
                pantalla.innerText = ""
                recien_calculado = False
            pantalla.innerText = pantalla.innerText + accion.value

        elif "operacion" in accion.className:
            if pantalla.innerText == "" or pantalla.innerText == "Error :(":
                if accion.value == "-":
                    pantalla.innerText= "-"
                    recien_calculado= False
            
            else:
                recien_calculado= False
                ultimo= pantalla.innerText[-1]

            if ultimo not in signos:
                pantalla.innerText= pantalla.innerText + accion.value 
            
            elif accion.value == "-" and len(pantalla.innerText) > 1 and pantalla.innerText[-2] not in signos:
                pantalla.innerText= pantalla.innerText + accion.value

        elif accion.id == "ac":
            pantalla.innerText= ""
            recien_calculado= False

        elif accion.id == "c":
            if pantalla.innerText == "Error :(":
                pantalla.innerText = ""
            else:
                pantalla.innerText= pantalla.innerText[:-1]
            recien_calculado= False

        elif accion.id == "igual":
            if pantalla.innerText != "" and pantalla.innerText != "Error :(":
                try:
                    pantalla.innerText= str(eval(pantalla.innerText))
                    recien_calculado = True
                except Exception:
                    pantalla.innerText= "Error :("
                    recien_calculado= False        
        
        accion.blur()
    await asyncio.sleep(0.05)
