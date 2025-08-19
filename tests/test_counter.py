#testar contador
#importar modulo do counter
from crawler.counter import count_words

#testar contador
def main():
    text = input("Digite uma frase: ")
    word_counts = count_words(text)
    for word, count in word_counts.items():
        print(f"{word}: {count}")
    print(f"Total de palavras: {len(word_counts)}")
    return word_counts

if __name__ == "__main__":
    main()
