#!/usr/bin/env python3
"""
Script de Análise de Dados com Bibliotecas Atualizadas
Demonstra o uso de pandas, numpy, matplotlib e requests
Autor: Lucas Eduardo Oliveira Rosa
Data: 2025-11-06
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import requests
from datetime import datetime, timedelta
import json


def gerar_dados_exemplo():
    """Gera um dataset de exemplo para análise."""
    np.random.seed(42)
    
    # Gerar datas dos últimos 30 dias
    datas = pd.date_range(end=datetime.now(), periods=30, freq='D')
    
    # Gerar dados simulados de vendas
    vendas = np.random.randint(100, 500, size=30)
    custos = vendas * np.random.uniform(0.4, 0.6, size=30)
    lucro = vendas - custos
    
    # Criar DataFrame
    df = pd.DataFrame({
        'data': datas,
        'vendas': vendas,
        'custos': custos,
        'lucro': lucro,
        'margem': (lucro / vendas) * 100
    })
    
    return df


def analisar_dados(df):
    """Realiza análise estatística dos dados."""
    print("=" * 60)
    print("ANÁLISE ESTATÍSTICA DE VENDAS")
    print("=" * 60)
    print(f"\nPeríodo: {df['data'].min().date()} até {df['data'].max().date()}")
    print(f"\nTotal de registros: {len(df)}")
    
    print("\n--- ESTATÍSTICAS DESCRITIVAS ---")
    print(f"\nVendas Totais: R$ {df['vendas'].sum():,.2f}")
    print(f"Vendas Médias: R$ {df['vendas'].mean():,.2f}")
    print(f"Vendas Máximas: R$ {df['vendas'].max():,.2f}")
    print(f"Vendas Mínimas: R$ {df['vendas'].min():,.2f}")
    
    print(f"\nLucro Total: R$ {df['lucro'].sum():,.2f}")
    print(f"Lucro Médio: R$ {df['lucro'].mean():,.2f}")
    print(f"Margem Média: {df['margem'].mean():.2f}%")
    
    return df.describe()


def criar_visualizacao(df):
    """Cria visualizações dos dados."""
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('Dashboard de Análise de Vendas', fontsize=16, fontweight='bold')
    
    # Gráfico 1: Vendas ao longo do tempo
    axes[0, 0].plot(df['data'], df['vendas'], marker='o', color='#2E86AB', linewidth=2)
    axes[0, 0].set_title('Vendas Diárias', fontweight='bold')
    axes[0, 0].set_xlabel('Data')
    axes[0, 0].set_ylabel('Vendas (R$)')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].tick_params(axis='x', rotation=45)
    
    # Gráfico 2: Lucro ao longo do tempo
    axes[0, 1].plot(df['data'], df['lucro'], marker='s', color='#06A77D', linewidth=2)
    axes[0, 1].set_title('Lucro Diário', fontweight='bold')
    axes[0, 1].set_xlabel('Data')
    axes[0, 1].set_ylabel('Lucro (R$)')
    axes[0, 1].grid(True, alpha=0.3)
    axes[0, 1].tick_params(axis='x', rotation=45)
    
    # Gráfico 3: Distribuição de vendas
    axes[1, 0].hist(df['vendas'], bins=15, color='#F18F01', alpha=0.7, edgecolor='black')
    axes[1, 0].set_title('Distribuição de Vendas', fontweight='bold')
    axes[1, 0].set_xlabel('Vendas (R$)')
    axes[1, 0].set_ylabel('Frequência')
    axes[1, 0].grid(True, alpha=0.3, axis='y')
    
    # Gráfico 4: Margem de lucro
    axes[1, 1].bar(df['data'], df['margem'], color='#C73E1D', alpha=0.7)
    axes[1, 1].set_title('Margem de Lucro (%)', fontweight='bold')
    axes[1, 1].set_xlabel('Data')
    axes[1, 1].set_ylabel('Margem (%)')
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    axes[1, 1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    plt.savefig('/home/ubuntu/github-demo-project/analise_vendas.png', dpi=300, bbox_inches='tight')
    print("\n✓ Visualização salva em: analise_vendas.png")
    plt.close()


def buscar_dados_api():
    """Demonstra integração com API externa."""
    print("\n" + "=" * 60)
    print("INTEGRAÇÃO COM API EXTERNA")
    print("=" * 60)
    
    try:
        # Buscar dados de exemplo de uma API pública
        response = requests.get('https://api.github.com/users/eusoulucas', timeout=10)
        
        if response.status_code == 200:
            dados = response.json()
            print(f"\n✓ Dados obtidos com sucesso da API GitHub")
            print(f"\nUsuário: {dados['name']}")
            print(f"Login: {dados['login']}")
            print(f"Empresa: {dados['company']}")
            print(f"Localização: {dados['location']}")
            print(f"Repositórios Públicos: {dados['public_repos']}")
            print(f"Seguidores: {dados['followers']}")
            print(f"Seguindo: {dados['following']}")
            
            return dados
        else:
            print(f"\n✗ Erro ao buscar dados: Status {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        print(f"\n✗ Erro na requisição: {e}")
        return None


def salvar_relatorio(df, stats):
    """Salva relatório em formato JSON."""
    relatorio = {
        'data_geracao': datetime.now().isoformat(),
        'periodo': {
            'inicio': str(df['data'].min()),
            'fim': str(df['data'].max())
        },
        'metricas': {
            'vendas_total': float(df['vendas'].sum()),
            'vendas_media': float(df['vendas'].mean()),
            'lucro_total': float(df['lucro'].sum()),
            'lucro_medio': float(df['lucro'].mean()),
            'margem_media': float(df['margem'].mean())
        },
        'estatisticas': json.loads(stats.to_json())
    }
    
    with open('/home/ubuntu/github-demo-project/relatorio.json', 'w', encoding='utf-8') as f:
        json.dump(relatorio, f, indent=2, ensure_ascii=False)
    
    print("\n✓ Relatório salvo em: relatorio.json")


def main():
    """Função principal."""
    print("\n" + "=" * 60)
    print("SCRIPT DE ANÁLISE DE DADOS - VERSÃO ATUALIZADA")
    print("=" * 60)
    print(f"\nVersões das bibliotecas:")
    print(f"  • pandas: {pd.__version__}")
    print(f"  • numpy: {np.__version__}")
    print(f"  • matplotlib: {plt.matplotlib.__version__}")
    print(f"  • requests: {requests.__version__}")
    
    # Gerar e analisar dados
    df = gerar_dados_exemplo()
    stats = analisar_dados(df)
    
    # Criar visualizações
    print("\n" + "=" * 60)
    print("GERANDO VISUALIZAÇÕES")
    print("=" * 60)
    criar_visualizacao(df)
    
    # Buscar dados de API
    buscar_dados_api()
    
    # Salvar relatório
    print("\n" + "=" * 60)
    print("SALVANDO RELATÓRIO")
    print("=" * 60)
    salvar_relatorio(df, stats)
    
    print("\n" + "=" * 60)
    print("ANÁLISE CONCLUÍDA COM SUCESSO!")
    print("=" * 60)


if __name__ == "__main__":
    main()
