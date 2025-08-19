# 🕷️ Python Web Crawler

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-Em%20Desenvolvimento-yellow)

---

## 📌 Descrição
Este projeto é um **crawler simples em Python**. Ele acessa páginas da web, extrai links, coleta textos e faz a contagem de palavras.

---

## 🚀 Estrutura do Projeto

```
crawler/
│── __init__.py
│── core.py       # Núcleo do crawler
│── parser.py     # Extração de links e textos
│── counter.py    # Contador de palavras
│── utils.py      # Funções auxiliares
main.py           # Arquivo principal
```

---

## ⚙️ Funcionalidades
- Extrair todos os links de uma página 🌐  
- Extrair o texto de páginas HTML 📝  
- Contar palavras e gerar estatísticas 🔢  
- Rodar em loop sobre múltiplos links 🔄  

---

## 📦 Instalação

Clone o repositório e instale as dependências:

```bash
git clone https://github.com/seu-usuario/python-crawler.git
cd python-crawler
pip install -r requirements.txt
```

---

## ▶️ Como Usar

```bash
python main.py https://exemplo.com
```

---

## 📊 Exemplo de Saída

```
Links encontrados:
 - https://exemplo.com/page1
 - https://exemplo.com/page2

Contagem de palavras:
python: 5
crawler: 3
exemplo: 2
```

---

## 📜 Licença
Este projeto está sob a licença MIT.  
Sinta-se livre para usar, modificar e compartilhar 🚀
