import csv
import os

def carregar_limpar_csv(caminho):
    if not os.path.exists(caminho):
        print(f"Erro: Arquivo '{caminho}' não encontrado.")
        return []
        
    with open(caminho, mode='r', encoding='utf-8') as f:
        registros_unicos = set(tuple(sorted(linha.items())) for linha in csv.DictReader(f))
        return [dict(tupla) for tupla in registros_unicos]

def relacionar_dados(pedidos, produtos):
    catalogo = {prod['id_produto']: prod for prod in produtos}
    return [
        {**ped, 'produto_info': catalogo[ped['id_produto']]} 
        for ped in pedidos if ped['id_produto'] in catalogo
    ]

def faturamento_por_categoria(dados):
    faturamento = {}
    pedidos_validos = [p for p in dados if p['status'].lower() != 'cancelado']
    
    for p in pedidos_validos:
        cat = p['produto_info']['categoria']
        qtd = int(p['quantidade'])
        preco = float(p['produto_info']['preco'])
        faturamento[cat] = faturamento.get(cat, 0.0) + (qtd * preco)
        
    return faturamento

def maiores_volumes(dados):
    vol_clientes, vol_produtos = {}, {}
    pedidos_validos = [p for p in dados if p['status'].lower() != 'cancelado']
    
    for p in pedidos_validos:
        qtd = int(p['quantidade'])
        cli = p['cliente']
        nome_prod = p['produto_info']['nome']
        
        vol_clientes[cli] = vol_clientes.get(cli, 0) + qtd
        vol_produtos[nome_prod] = vol_produtos.get(nome_prod, 0) + qtd
        
    cliente_top = max(vol_clientes.items(), key=lambda x: x[1])
    produto_top = max(vol_produtos.items(), key=lambda x: x[1])
    
    return cliente_top, produto_top

def comparar_clientes(dados, cliente1, cliente2):
    prods_c1 = {p['produto_info']['nome'] for p in dados if p['cliente'] == cliente1}
    prods_c2 = {p['produto_info']['nome'] for p in dados if p['cliente'] == cliente2}
    
    em_comum = prods_c1 & prods_c2
    exclusivos_c1 = prods_c1 - prods_c2
    exclusivos_c2 = prods_c2 - prods_c1
    
    return em_comum, exclusivos_c1, exclusivos_c2

def main():
    caminho_ped = 'dados/pedidos.csv' if os.path.exists('dados/pedidos.csv') else 'pedidos.csv'
    caminho_prod = 'dados/produtos.csv' if os.path.exists('dados/produtos.csv') else 'produtos.csv'
    
    pedidos = carregar_limpar_csv(caminho_ped)
    produtos = carregar_limpar_csv(caminho_prod)
    
    if not pedidos or not produtos:
        print("Erro ao carregar os arquivos CSV.")
        return

    dados = relacionar_dados(pedidos, produtos)

    print("="*55)
    print("PAINEL DE ANÁLISE DE DADOS DO E-COMMERCE")
    print("="*55)
    print(f"Total de pedidos limpos: {len(pedidos)}")
    print(f"Total de produtos no catálogo: {len(produtos)}")
    print(f"Registros vinculados: {len(dados)}")
    
    print("\n1. FATURAMENTO POR CATEGORIA")
    fat = faturamento_por_categoria(dados)
    for cat, valor in sorted(fat.items(), key=lambda x: x[1], reverse=True):
        print(f"   • {cat:<15}: R$ {valor:10,.2f}")

    print("\n2. MAIORES VOLUMES DE COMPRAS")
    cli_top, prod_top = maiores_volumes(dados)
    print(f"   • Cliente com maior volume : {cli_top[0]} ({cli_top[1]} itens)")
    print(f"   • Produto mais vendido      : {prod_top[0]} ({prod_top[1]} unidades)")

    print("\n3. COMPARAÇÃO DE CARRINHOS (OPERAÇÕES DE CONJUNTOS)")
    clientes = list({p['cliente'] for p in dados})
    if len(clientes) >= 2:
        c1, c2 = clientes[0], clientes[1]
        comum, exc1, exc2 = comparar_clientes(dados, c1, c2)
        print(f"   Comparando '{c1}' vs '{c2}':")
        print(f"   • Em comum (Interseção)  : {', '.join(comum) if comum else 'Nenhum item em comum'}")
        print(f"   • Exclusivos de {c1}     : {', '.join(exc1) if exc1 else 'Nenhum'}")
        print(f"   • Exclusivos de {c2}     : {', '.join(exc2) if exc2 else 'Nenhum'}")

    print("="*55)

if __name__ == "__main__":
    main()