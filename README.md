# TED 01 - E-commerce (Cenário 05)

## Integrantes
- Gabriel Silva da Rocha (17.1.51556)
- Vitor Feldkircher (26.1.18554)

## Cenário Recebido
Cenário 05 (E-commerce): Análise dos dados de vendas da loja contidos nos arquivos `pedidos.csv` e `produtos.csv`.

## Descrição da Solução
O programa lê os arquivos de pedidos e produtos, remove as linhas que estão repetidas, junta as informações do produto diretamente no seu pedido correspondente e calcula métricas como faturamento por categoria, produtos mais vendidos e comparação de compras entre clientes.

## Estruturas de Dados Utilizadas
- **Listas e Tuplas:** Para armazenar as linhas lidas e ajudar na remoção de dados repetidos.
- **Dicionários:** Para organizar os dados de cada pedido e produto, guardando as informações do produto dentro da ficha do próprio pedido.
- **Conjuntos (Sets):** Para apagar linhas duplicadas e comparar compras entre clientes (usando `&` para ver o que compraram em comum e `-` para ver as diferenças).
- **List e Dict Comprehension:** Comandos simplificados em Python para criar e filtrar listas e dicionários de forma rápida.

## Principais Análises Realizadas
- **Faturamento por Categoria:** Soma das vendas de cada categoria, ignorando os pedidos que foram cancelados.
- **Maiores Volumes:** Identificação do cliente que mais comprou e do produto mais vendido da loja.
- **Comparação de Clientes:** Análise entre dois clientes para descobrir quais produtos ambos compraram e quais foram comprados por apenas um deles.

## Como Executar
1. Python 3 instalado no computador.
2. Mantenha os arquivos `pedidos.csv` e `produtos.csv` dentro da pasta `dados/`.
3. Abra a pasta principal `ted-01-python-colecoes` na sua IDE (VS Code, PyCharm, etc.).
4. Para rodar o programa:
   - **Pela IDE:** Abra o arquivo `src/main.py` e clique no botão **Run** (Executar).
   - **Pelo Terminal:** Abra o terminal na pasta raiz do projeto e execute:
     `python src/main.py`
