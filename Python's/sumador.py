import asyncio
from pyscript import document

# 1. Conectar con la pantalla y crear las variables de memoria
pantalla = document.getElementById("resultado")
pantalla.innerText = ""

num1 = ""
operador = ""
num2 = ""
recien_calculado = False

while True:
    accion = document.activeElement

    if accion is not None and accion.tagName == "BUTTON":
        if "tecla" in accion.className:
            valor = accion.value

            if pantalla.innerText == "Error" or (recien_calculado and operador == ""):
                num1 = ""
                pantalla.innerText = ""
                recien_calculado = False

            if operador == "":
                if valor == "." and (num1 == "" or num1 == "-" or "." in num1):
                    pass
                else:
                    num1 += valor
                    pantalla.innerText = num1

            else:
                if valor == "." and (num2 == "" or num2 == "-" or "." in num2):
                    pass
                else:
                    num2 += valor
                    pantalla.innerText = num1 + operador + num2

        elif "operacion" in accion.className:
            op = accion.value

            if pantalla.innerText == "Error":
                num1 = ""
                operador = ""
                num2 = ""
                pantalla.innerText = ""

            
            if num1 == "":
                if op == "-":
                    num1 = "-"
                    pantalla.innerText = num1


            elif num1 != "-" and operador == "":
                operador = op
                recien_calculado = False
                pantalla.innerText = num1 + operador

            
            elif operador != "" and num2 == "":
                if op == "-":
                    num2 = "-"
                else:
                    operador = op
                pantalla.innerText = num1 + operador + num2

    
            elif num2 != "" and num2 != "-":
                n1 = float(num1)
                n2 = float(num2)
                if operador == "/" and n2 == 0:
                    num1 = ""
                    operador = ""
                    num2 = ""
                    pantalla.innerText = "Error"
                else:
                    if operador == "+":
                        res = n1 + n2
                    elif operador == "-":
                        res = n1 - n2
                    elif operador == "*":
                        res = n1 * n2
                    elif operador == "/":
                        res = n1 / n2

                    if res == int(res):
                        res = int(res)

                    num1 = str(res)
                    operador = op
                    num2 = ""
                    pantalla.innerText = num1 + operador

        elif "borrar" in accion.className:
            if accion.id == "ac" or pantalla.innerText == "Error":
                num1 = ""
                operador = ""
                num2 = ""
                recien_calculado = False
                pantalla.innerText = ""
            elif accion.id == "c":
                if num2 != "":
                    num2 = num2[:-1]
                elif operador != "":
                    operador = ""
                elif num1 != "":
                    num1 = num1[:-1]
                recien_calculado = False
                pantalla.innerText = num1 + operador + num2

        elif accion.id == "igual":
            if num1 != "" and num1 != "-" and operador != "" and num2 != "" and num2 != "-":
                n1 = float(num1)
                n2 = float(num2)

                if operador == "/" and n2 == 0:
                    num1 = ""
                    operador = ""
                    num2 = ""
                    recien_calculado = False
                    pantalla.innerText = "Error"
                else:
                    if operador == "+":
                        res = n1 + n2
                    elif operador == "-":
                        res = n1 - n2
                    elif operador == "*":
                        res = n1 * n2
                    elif operador == "/":
                        res = n1 / n2

                    if res == int(res):
                        res = int(res)

                    num1 = str(res)
                    operador = ""
                    num2 = ""
                    recien_calculado = True
                    pantalla.innerText = num1

        accion.blur()

    await asyncio.sleep(0.05)
