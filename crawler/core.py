#core é onde o crawler vai rodar
#importar modulos e bibliotecas
from crawler.parser import extrair_links, extrair_texto
from crawler.counter import count_words

#funcao do crawler
def crawl(url):
    links = extrair_links(url)
    texts = extrair_texto(url)
    word_counts = count_words(texts)
    return links, texts, word_counts
#definir loop para acessar cada link
def crawl_loop(start_url, max_depth=3):
    visited = set()
    to_visit = [start_url]
    all_links = []
    all_texts = []
    all_word_counts = {}

    depth = 0
    while to_visit and depth < max_depth:
        url = to_visit.pop(0)
        if url in visited:
            continue

        links, texts, word_counts = crawl(url)

        visited.add(url)
        all_links.extend(links)
        all_texts.extend(texts)

        # mesclar dicionários de contagem
        for word, count in word_counts.items():
            all_word_counts[word] = all_word_counts.get(word, 0) + count

        # enfileirar novos links
        for link in links:
            if link not in visited:
                to_visit.append(link)

        depth += 1

    return all_links, all_texts, all_word_counts