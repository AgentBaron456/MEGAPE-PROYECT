dic_espaniol_morse = {
                        'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.',
                        'H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.',
                        'Ñ':'--.--','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...',
                        'T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--',
                        'Z':'--..','0':'-----','1':'.----','2':'..---','3':'...--','4':'....-',
                        '5':'.....','6':'-....','7':'--...','8':'---..','9':'----.',
                        '.':'.-.-.-',',':'--..--','?':'..--..','"':'.-..-.'}


dic_morse_espaniol = {
                        '.-':'A','-...':'B','-.-.':'C','-..':'D','.':'E','..-.':'F','--.':'G',
                        '....':'H','..':'I','.---':'J','-.-':'K','.-..':'L','--':'M','-.':'N',
                        '--.--':'Ñ','---':'O','.--.':'P','--.-':'Q','.-.':'R','...':'S',
                        '-':'T','..-':'U','...-':'V','.--':'W','-..-':'X','-.--':'Y',
                        '--..':'Z','-----':'0','.----':'1','..---':'2','...--':'3',
                        '....-':'4','.....':'5','-....':'6','--...':'7','---..':'8',
                        '----.':'9','.-.-.-':'.','--..--':',','..--..':'?','.-..-.':'"'}


texto = input("ingresar texto: ")
for letra in texto:
    print(dic_espaniol_morse(letra.upper(), sep="|", end= ""))

def menu():
    titulo = "traductor pythonero"
    opciones = ["1. Traducir Español -> Morse",
                "2.Ver traducciones guardadas", 
                "3. Salir"]
    print(titulo)
    for linea in opciones:
        print(f"\t{linea}")

opcion = input("favor ingreaar la opcion")
while True:
    match opcion:
        case "1":
            pass
            #leer un texto y traducrilo.

        case "2":
            pass
            #Leer el archvo plano y mostrar todas las líneas.
        case _:
            print("gracias por usar nestro servicios")









