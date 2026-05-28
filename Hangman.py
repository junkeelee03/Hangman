
from random_word import RandomWords

imagen_ahorcado = ['''

   +---+
   |   |
       |
       |
       |
       |

=========''', '''

  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''

  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

def palabra_random():
    r = RandomWords()
    x = r.get_random_word()
    return x


def interfaz(imagen_ahorcado, letras_incorrectas, letras_correctas, palabra_secreta):
    print(imagen_ahorcado[len(letras_incorrectas)])
    print()

    print("Incorrect letters:", end=" ")
    for letra in letras_incorrectas:
        print(letra, end=' ')
    print()

    espacios = "_" * len(palabra_secreta)

    for i in range(len(palabra_secreta)):
        if palabra_secreta[i] in letras_correctas:
            espacios = espacios[:i] + palabra_secreta[i] + espacios[i + 1:]

    for letra in espacios:
        print(letra, end=' ')
    print()


def obtener_intento(letras_probadas):
    while True:
        intento = input("Your letter: ")
        intento = intento.lower()
        if len(intento) != 1:
            print("Please, enter A letter: ")
        elif intento in letras_probadas:
            print("You've already tried that letter. Try another: ")
        elif intento not in 'qwertyuiopasdfghjklzxcvbnm':
            print("Please input a LETTER: ")
        else:
            return intento


def jugar_otra_vez():
    print("Do you want to play again? (yes or no)")
    return input().lower().startswith('y')

def nombre():
    return True
        

print("HANGMAN")
letras_incorrectas = ''
letras_correctas = ''
palabra_secreta = palabra_random()
juego_terminado = False

while True:

    interfaz(imagen_ahorcado, letras_incorrectas, letras_correctas, palabra_secreta)
    if nombre():
        intento = obtener_intento(letras_incorrectas + letras_correctas)

        if intento in palabra_secreta:
            letras_correctas = letras_correctas + intento

            todas_las_letras = True
            for i in range(len(palabra_secreta)):
                if palabra_secreta[i] not in letras_correctas:
                    todas_las_letras = False
                    break
            if todas_las_letras:
                print("The secret word is " + palabra_secreta + ", you won!!!!!")
                juego_terminado = True
        else:
            letras_incorrectas = letras_incorrectas + intento

            if len(letras_incorrectas) == len(imagen_ahorcado) - 1:
                interfaz(imagen_ahorcado, letras_incorrectas, letras_correctas, palabra_secreta)
                print("No more tries \nAfter " + str(
                    len(letras_incorrectas)) + " incorrect letters and " + str(
                    len(letras_correctas)) + " correct letters, the secret word was '" + palabra_secreta + "'")
                juego_terminado = True

        if juego_terminado:
            if jugar_otra_vez():
                letras_incorrectas = ''
                letras_correctas = ''
                juego_terminado = False
                palabra_secreta = palabra_random()
            else:
                break
    else:
        print("perdiste")
        print("La palabra era: " + palabra_secreta)
        break