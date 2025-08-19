#contador de palavras em uma página analisada no parser.py
#importando as bibliotecas necessárias

import collections

#função para contar palavras em uma página
def count_words(text):
    word_counts = collections.Counter(text.split())
    return dict(word_counts)
