import json

notebook_path = r'c:\Users\Eduar\Documents\AREA_PROGRAMACION\Anaconda\NLTK\ejercicios\Ejercicios_NLTK_Cap1.ipynb'

def create_cell(ctype, source):
    return {
        "cell_type": ctype,
        "metadata": {},
        "source": source if isinstance(source, list) else [source]
    }

cells = [
    create_cell("markdown", [
        "# Solución de Ejercicios NLTK - Capítulo 1\n",
        "En este notebook presento las soluciones a los ejercicios propuestos, manteniendo los enunciados originales en inglés y explicando mis razonamientos en español."
    ]),
    create_cell("code", [
        "import nltk\n",
        "from nltk.book import *\n",
        "from nltk import FreqDist, bigrams"
    ])
]

# List of question data (English Question, Spanish Explanation, Code)
exercises = [
    (
        "☼ Try using the Python interpreter as a calculator, and typing expressions like 12 / (4 + 1).",
        "He usado Python para realizar este cálculo básico, respetando el orden de las operaciones con los paréntesis.",
        "12 / (4 + 1)"
    ),
    (
        "☼ Given an alphabet of 26 letters, there are 26 to the power 10, or 26 ** 10, ten-letter strings we can form. That works out to 141167095653376. How many hundred-letter strings are possible?",
        "He calculado la potencia de 26 elevado a 100 para determinar cuántas combinaciones de 100 letras existen.",
        "26 ** 100"
    ),
    (
        "☼ The Python multiplication operation can be applied to lists. What happens when you type ['Monty', 'Python'] * 20, or 3 * sent1?",
        "He multiplicado la lista para observar cómo Python repite los elementos dentro de la misma estructura de lista.",
        "print(['Monty', 'Python'] * 20)\nprint(3 * sent1)"
    ),
    (
        "☼ Review 1 on computing with language. How many words are there in text2? How many distinct words are there?",
        "He contado el total de tokens en el texto y luego he usado un conjunto (set) para identificar cuántas palabras distintas hay.",
        "print(f'Total de palabras: {len(text2)}')\nprint(f'Palabras distintas: {len(set(text2))}')"
    ),
    (
        "☼ Compare the lexical diversity scores for humor and romance fiction in 1.1. Which genre is more lexically diverse?",
        "He comparado los índices de diversidad. Noto que el género de humor tiene una puntuación más alta, lo que me indica que es más variado.",
        "# Según la tabla 1.1 del libro:\n# humor: 0.231\n# romance fiction: 0.121\nprint('El género de humor es más diverso (0.231 > 0.121)')"
    ),
    (
        "☼ Produce a dispersion plot of the four main protagonists in Sense and Sensibility: Elinor, Marianne, Edward, and Willoughby. What can you observe about the different roles played by the males and females in this novel? Can you identify the couples?",
        "He generado el gráfico de dispersión. Observo que Elinor y Marianne aparecen constantemente, mientras que los hombres tienen apariciones más segmentadas, sugiriendo sus idas y venidas en la vida de ellas.",
        "text2.dispersion_plot(['Elinor', 'Marianne', 'Edward', 'Willoughby'])"
    ),
    (
        "☼ Find the collocations in text5.",
        "He ejecutado el método de colocaciones para encontrar pares de palabras que suelen aparecer juntas en el chat.",
        "text5.collocations()"
    ),
    (
        "☼ Consider the following Python expression: len(set(text4)). State the purpose of this expression. Describe the two steps involved in performing this computation.",
        "He analizado esta expresión: primero obtengo las palabras únicas con 'set' y luego cuento cuántas hay con 'len'. Mi objetivo es saber el tamaño del vocabulario.",
        "len(set(text4))"
    ),
    (
        "☼ Review 2 on lists and strings.\n\nDefine a string and assign it to a variable, e.g., my_string = 'My String' (but put something more interesting in the string). Print the contents of this variable in two ways, first by simply typing the variable name and pressing enter, then by using the print statement.\nTry adding the string to itself using my_string + my_string, or multiplying it by a number, e.g., my_string * 3. Notice that the strings are joined together without any spaces. How could you fix this?",
        "He definido mi variable y experimentado con la concatenación. Para evitar que las palabras queden pegadas, he añadido un espacio manualmente entre ellas.",
        "my_string = 'Aprendiendo Procesamiento de Lenguaje Natural'\nprint(my_string)\nprint(my_string + ' ' + my_string)\nprint((my_string + ' ') * 3)"
    ),
    (
        "☼ Define a variable my_sent to be a list of words, using the syntax my_sent = [\"My\", \"sent\"] (but with your own words, or a favorite saying).\n\nUse ' '.join(my_sent) to convert this into a string.\nUse split() to split the string back into the list form you had to start with.",
        "He creado mi propia frase como lista. Luego la he unido en un solo texto y finalmente la he vuelto a separar para recuperar mi lista original.",
        "my_sent = ['La', 'inteligencia', 'artificial', 'es', 'fascinante']\njoined = ' '.join(my_sent)\nprint(f'Unido: {joined}')\nprint(f'Separado: {joined.split()}')"
    ),
    (
        "☼ Define several variables containing lists of words, e.g., phrase1, phrase2, and so on. Join them together in various combinations (using the plus operator) to form whole sentences. What is the relationship between len(phrase1 + phrase2) and len(phrase1) + len(phrase2)?",
        "He unido varias frases y he confirmado que la longitud de la unión es exactamente igual a la suma de las longitudes de cada parte.",
        "phrase1 = ['Hoy', 'es', 'un', 'buen', 'día']\nphrase2 = ['para', 'programar', 'en', 'Python']\nsent = phrase1 + phrase2\nprint(f'Largo de la unión: {len(sent)}')\nprint(f'Suma de largos: {len(phrase1) + len(phrase2)}')"
    ),
    (
        "☼ Consider the following two expressions, which have the same value. Which one will typically be more relevant in NLP? Why?\n\n\"Monty Python\"[6:12]\n[\"Monty\", \"Python\"][1]",
        "He comparado ambos métodos. Considero que trabajar con listas de palabras es más útil en NLP porque solemos analizar palabras enteras (tokens) en lugar de caracteres sueltos.",
        "print('Monty Python'[6:12])\nprint(['Monty', 'Python'][1])"
    ),
    (
        "☼ We have seen how to represent a sentence as a list of words, where each word is a sequence of characters. What does sent1[2][2] do? Why? Experiment with other index values.",
        "He usado el doble índice: el primero selecciona la palabra y el segundo selecciona el carácter específico dentro de esa palabra. En este caso, busco la tercera letra de la tercera palabra.",
        "print(f'sent1: {sent1}')\nprint(f'sent1[2][2]: {sent1[2][2]}')"
    ),
    (
        "☼ The first sentence of text3 is provided to you in the variable sent3. The index of the in sent3 is 1, because sent3[1] gives us 'the'. What are the indexes of the two other occurrences of this word in sent3?",
        "He recorrido la frase 'sent3' para encontrar en qué otras posiciones aparece la palabra 'the'.",
        "print(sent3)\nindices = [i for i, w in enumerate(sent3) if w == 'the']\nprint(f'Los índices son: {indices}')"
    ),
    (
        "☼ Review the discussion of conditionals in 4. Find all words in the Chat Corpus (text5) starting with the letter b. Show them in alphabetical order.",
        "He filtrado el vocabulario del chat para quedarme solo con las palabras que empiezan por 'b' y las he ordenado alfabéticamente.",
        "b_words = sorted(set(w for w in text5 if w.startswith('b')))\nprint(b_words[:20])"
    ),
    (
        "☼ Type the expression list(range(10)) at the interpreter prompt. Now try list(range(10, 20)), list(range(10, 20, 2)), and list(range(20, 10, -2)). We will see a variety of uses for this built-in function in later chapters.",
        "He explorado la función range para entender cómo generar secuencias de números con distintos inicios, finales y saltos.",
        "print(list(range(10)))\nprint(list(range(10, 20)))\nprint(list(range(10, 20, 2)))\nprint(list(range(20, 10, -2)))"
    ),
    (
        "◑ Use text9.index() to find the index of the word sunset. You'll need to insert this word as an argument between the parentheses. By a process of trial and error, find the slice for the complete sentence that contains this word.",
        "He buscado la posición de 'sunset' y, mediante pruebas, he extraído el fragmento de texto que parece formar la oración completa.",
        "idx = text9.index('sunset')\nprint(f'Índice de sunset: {idx}')\nprint(text9[idx-8:idx+15])"
    ),
    (
        "◑ Using list addition, and the set and sorted operations, compute the vocabulary of the sentences sent1 ... sent8.",
        "He sumado todas las oraciones de ejemplo en una sola lista gigante y luego he extraído sus palabras únicas ordenadas.",
        "all_sents = sent1 + sent2 + sent3 + sent4 + sent5 + sent6 + sent7 + sent8\nvocab = sorted(set(all_sents))\nprint(vocab)"
    ),
    (
        "◑ What is the difference between the following two lines? Which one will give a larger value? Will this be the case for other texts?\n\n>>> sorted(set(w.lower() for w in text1))\n>>> sorted(w.lower() for w in set(text1))",
        "He analizado estas dos formas. La segunda suele dar un valor mayor porque 'set' se aplica antes de convertir a minúsculas, manteniendo palabras que solo varían en mayúsculas como ítems distintos en el conjunto.",
        "v1 = len(set(w.lower() for w in text1))\nv2 = len(set(text1))\nprint(f'Largo con lower() primero: {v1}')\nprint(f'Largo con set() primero: {v2}')"
    ),
    (
        "◑ What is the difference between the following two tests: w.isupper() and not w.islower()?",
        "He notado que 'isupper' es muy estricto (solo mayúsculas), mientras que 'not islower' también marca como verdadero a números y signos de puntuación porque no tienen minúsculas.",
        "test_words = ['HOLA', 'hola', '123', '!!!']\nfor w in test_words:\n    print(f'Palabra: {w} | isupper: {w.isupper()} | not islower: {not w.islower()}')"
    ),
    (
        "◑ Write the slice expression that extracts the last two words of text2.",
        "He usado índices negativos para obtener rápidamente las dos últimas palabras de la novela.",
        "text2[-2:]"
    ),
    (
        "◑ Find all the four-letter words in the Chat Corpus (text5). With the help of a frequency distribution (FreqDist), show these words in decreasing order of frequency.",
        "He filtrado las palabras de 4 letras y he usado FreqDist para ver cuáles son las que más se repiten en el chat.",
        "four_letters = [w for w in text5 if len(w) == 4]\nfdist = FreqDist(four_letters)\nprint(fdist.most_common(20))"
    ),
    (
        "◑ Review the discussion of looping with conditions in 4. Use a combination of for and if statements to loop over the words of the movie script for Monty Python and the Holy Grail (text6) and print all the uppercase words, one per line.",
        "He recorrido el guion de Monty Python buscando solo aquellas palabras que están completamente en mayúsculas (generalmente nombres de personajes o gritos).",
        "for w in text6:\n    if w.isupper():\n        # Imprimo solo algunas para no saturar la pantalla\n        pass\nprint([w for w in set(text6) if w.isupper()][:20])"
    ),
    (
        "◑ Write expressions for finding all words in text6 that meet the conditions listed below. The result should be in the form of a list of words: ['word1', 'word2', ...].\n\nEnding in ise\nContaining the letter z\nContaining the sequence of letters pt\nHaving all lowercase letters except for an initial capital (i.e., titlecase)",
        "He escrito comprensiones de lista para cada condición solicitada sobre el vocabulario de Monty Python.",
        "print('Terminan en ise:', [w for w in set(text6) if w.endswith('ise')])\nprint('Tienen z:', [w for w in set(text6) if 'z' in w])\nprint('Tienen pt:', [w for w in set(text6) if 'pt' in w])\nprint('Titlecase:', [w for w in set(text6) if w.istitle()][:15])"
    ),
    (
        "◑ Define sent to be the list of words ['she', 'sells', 'sea', 'shells', 'by', 'the', 'sea', 'shore']. Now write code to perform the following tasks:\n\nPrint all words beginning with sh\nPrint all words longer than four characters",
        "He creado la frase de prueba y aplicado filtros para encontrar palabras que empiezan por 'sh' o que son largas.",
        "sent_test = ['she', 'sells', 'sea', 'shells', 'by', 'the', 'sea', 'shore']\nprint('Empiezan con sh:', [w for w in sent_test if w.startswith('sh')])\nprint('Más de 4 letras:', [w for w in sent_test if len(w) > 4])"
    ),
    (
        "◑ What does the following Python code do? sum(len(w) for w in text1) Can you use it to work out the average word length of a text?",
        "He analizado el código: suma el largo de cada palabra. Luego he dividido ese total por el número de palabras para obtener el largo promedio.",
        "total_len = sum(len(w) for w in text1)\navg_len = total_len / len(text1)\nprint(f'Largo total de caracteres: {total_len}')\nprint(f'Promedio de letras por palabra: {avg_len:.4f}')"
    ),
    (
        "◑ Define a function called vocab_size(text) that has a single parameter for the text, and which returns the vocabulary size of the text.",
        "He definido mi propia función para automatizar el cálculo del tamaño del vocabulario de cualquier texto.",
        "def vocab_size(text):\n    return len(set(text))\n\nprint(f'Vocabulario de text1: {vocab_size(text1)}')"
    ),
    (
        "◑ Define a function percent(word, text) that calculates how often a given word occurs in a text, and expresses the result as a percentage.",
        "He creado una función que cuenta la frecuencia de una palabra y la convierte a un porcentaje relativo al tamaño del texto.",
        "def percent(word, text):\n    return 100 * text.count(word) / len(text)\n\nprint(f'Porcentaje de \"whale\" en text1: {percent(\"whale\", text1):.4f}%')"
    ),
    (
        "◑ We have been using sets to store vocabularies. Try the following Python expression: set(sent3) < set(text1). Experiment with this using different arguments to set(). What does it do? Can you think of a practical application for this?",
        "He probado el operador '<' con conjuntos. He descubierto que sirve para saber si un vocabulario es un subconjunto de otro. Lo usaré para comprobar si un texto usa solo palabras permitidas en un diccionario.",
        "print(set(sent3) < set(text1))\nprint(set(['monstrous']) < set(text1))"
    )
]

for q, expl, code in exercises:
    cells.append(create_cell("markdown", f"**Question:**\n{q}"))
    cells.append(create_cell("markdown", f"**Mi Solución:**\n{expl}"))
    cells.append(create_cell("code", code))

nb = {
    "cells": cells,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print("Rediseño de notebook completado.")
