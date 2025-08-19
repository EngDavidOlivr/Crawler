#funcao do parser extrair textos e links da pagina
#importar bibliotecas necessárias
from bs4 import BeautifulSoup
import requests

from crawler.utils import normalize_link


#extrair links apenas os links html da pagina
def extrair_links(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    links = [normalize_link(url,link.get('href')) for link in soup.find_all('a') if link.get('href')]
    return links

#extrair textos da pagina
def extrair_texto(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    texts = soup.get_text(separator=" ", strip=True)
    return texts