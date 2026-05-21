# pedir ao utilizador que introduza uma palavra
user_word = input("Digite uma palavra: ")

# converter a palavra em maiúsculas
user_word = user_word.upper()

# criar uma variável vazia para armazenar a palavra sem vogais
word_without_vowels = ""

# percorrer cada letra da palavra
for letter in user_word:
  # verificar se a letra é uma vogal
  if letter in "AEIOU":
    # se for, ignorar e continuar o loop
    continue
  # se não for, adicionar à variável word_without_vowels
  else:
    word_without_vowels += letter

# imprimir a variável word_without_vowels
print(word_without_vowels)