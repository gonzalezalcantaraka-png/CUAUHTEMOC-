from langdetect import detect
import string
ALFABETO = string.ascii_lowercase + "0123456789"


def algoritmo_de_cifrado(texto_cifrado, clave_decifrado):
    """Descifra el texto cifrado a partir de una clave de descifrado"""
    
    texto_plano = ""
    for letra in texto_cifrado:
        if letra not in ALFABETO:
            texto_plano += letra
        else:
            indice_letra_cifrada = ALFABETO.index(letra)
            indice_letra_descifrada = indice_letra_cifrada - clave_decifrado
            texto_plano += ALFABETO[indice_letra_descifrada]

    return texto_plano

def FuerzaBruta(texto_cifrado):
    espacio_claves = range(len(ALFABETO))
    for clave in espacio_claves:
        texto_plano = algoritmo_de_cifrado(texto_cifrado, clave)
        lenguaje = detect(texto_plano)
        if lenguaje == 'es':
            print(f"El texto descifrado es: {texto_plano}" )
            print(f"La clave de descifrado es: {clave}")
            return
      

if __name__ == "__main__":
    texto_cifrado = input("Porfavor intriduce el texto cifrado: ").lower()
    #clave_decifrado = int(input("Porfavor introduce la clave de descifrado: "))

    #texto_plano = algoritmo_de_cifrado(texto_cifrado, clave_decifrado)
    #print(texto_plano)

    FuerzaBruta(texto_cifrado)
    
