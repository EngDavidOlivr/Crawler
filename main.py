# programa principal um crawler de web

# importando o modulo core
from crawler.core import crawl_loop

def main():
    url = input("Digite uma URL: ")
    links, texts, word_counts = crawl_loop(url)

    print("\n=== LINKS ENCONTRADOS ===")
    for link in links:
        print(link)

    print("\n=== TEXTOS EXTRAÍDOS ===")
    for t in texts:
        print(t[:100] + "...")

    print("\n=== CONTAGEM DE PALAVRAS ===")
    print(word_counts)

if __name__ == "__main__":
    main()
