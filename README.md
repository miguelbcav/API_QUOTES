# 📡 Quotes API – Flask, Requests & Web Scraping

Este projeto foi criado com o objetivo de **demonstrar domínio prático em desenvolvimento backend**, especialmente em:

- criação de **APIs REST com Flask**
- consumo de dados via **Requests**
- **web scraping** com BeautifulSoup
- estruturação e entrega de dados em **JSON**

Ele serve como uma **prova prática de conhecimento**, não apenas código teórico.

---

## 🎯 Objetivo do projeto

Este projeto existe para **mostrar que sei**:

- consumir dados de fontes externas (HTTP)
- interpretar e extrair dados de HTML
- estruturar dados de forma consistente
- expor esses dados através de uma API
- preparar o backend para consumo por frontend ou outros serviços

Ou seja: **transformar dados brutos em um serviço utilizável**.

---

## 🧠 O que este projeto demonstra tecnicamente

### ✅ Criação de API com Flask
- definição de rotas (`GET /quotes`)
- resposta em JSON
- configuração correta para UTF-8 (sem escape Unicode)

### ✅ Uso de Requests
- requisição HTTP controlada
- leitura de resposta HTML
- base para integração com APIs externas reais

### ✅ Web Scraping com BeautifulSoup
- uso de seletores CSS
- extração de múltiplos dados relacionados (texto, autor, tags)
- limpeza e organização dos dados

### ✅ Estruturação de dados
Os dados retornados seguem um padrão claro:

```json
{
  "texto": "Frase",
  "autor": "Autor",
  "tags": ["tag1", "tag2"]
}
