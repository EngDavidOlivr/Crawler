#programa teste do módulo parser
#importar o modulo parser
from crawler.parser import extrair_links, extrair_texto

#funcao principal do programa
def main():
    url = input("Digite uma url: ")
    links = extrair_links(url)
    texts = extrair_texto(url)
    print(links)
    print(texts)
    return links, texts

if __name__ == "__main__":
    main()
    print("Programa finalizado com sucesso!")