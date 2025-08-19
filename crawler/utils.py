#normalizar links relativos em absolutos
#importar bibliotecas necessárias
from urllib.parse import urljoin

#função para normalizar links relativos em absolutos
def normalize_link(parent_url, link):
    return urljoin(parent_url, link)
