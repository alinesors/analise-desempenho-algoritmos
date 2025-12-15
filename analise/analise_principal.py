"""
Análise Principal dos Algoritmos de Ordenação

Este script realiza a análise completa dos dados de desempenho dos algoritmos
de ordenação, gerando gráficos comparativos e tabelas de resultados.

Autor: Aline Sors
Data: Dezembro 2025
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path
import sys

# Adicionar o diretório raiz ao path para imports
sys.path.append(str(Path(__file__).parent.parent))
from config import *

# Configurações
plt.style.use(STYLE_DEFAULT)
sns.set_palette("husl")

def carregar_dados():
    """Carrega os dados do arquivo CSV"""
    try:
        df = pd.read_csv(DATA_FILE, encoding=ENCODING_DEFAULT)
        print(f"✅ Dados carregados com sucesso: {df.shape[0]} registros")
        return df
    except Exception as e:
        print(f"❌ Erro ao carregar dados: {e}")
        return None

def calcular_estatisticas(df):
    """Calcula médias e estatísticas por algoritmo e tamanho"""
    # Agrupa por Algoritmo e Tamanho, calculando médias
    stats = df.groupby(['Algoritmo', 'Tamanho']).agg({
        METRICAS['tempo']: ['mean', 'std', 'min', 'max'],
        METRICAS['comparacoes']: ['mean', 'std', 'min', 'max'],
        METRICAS['trocas']: ['mean', 'std', 'min', 'max']
    }).round(4)
    
    return stats

def criar_graficos_comparativos(df):
    """Cria gráficos comparativos de desempenho"""
    
    # Calcular médias por algoritmo e tamanho
    df_media = df.groupby(['Algoritmo', 'Tamanho']).mean().reset_index()
    
    # Criar figura com subplots
    fig, axes = plt.subplots(2, 2, figsize=FIGSIZE_DEFAULT)
    fig.suptitle('Análise Comparativa de Desempenho dos Algoritmos de Ordenação', 
                 fontsize=16, fontweight='bold')
    
    # Gráfico 1: Tempo vs Tamanho
    for algoritmo in df_media['Algoritmo'].unique():
        dados_alg = df_media[df_media['Algoritmo'] == algoritmo]
        axes[0,0].plot(dados_alg['Tamanho'], dados_alg[METRICAS['tempo']], 
                      marker='o', linewidth=2, label=algoritmo)
    
    axes[0,0].set_xlabel('Tamanho da Entrada (N)')
    axes[0,0].set_ylabel('Tempo Médio (ms)')
    axes[0,0].set_title('Tempo de Execução vs Tamanho da Entrada')
    axes[0,0].legend()
    axes[0,0].grid(True, alpha=0.3)
    axes[0,0].set_yscale('log')
    
    # Gráfico 2: Comparações vs Tamanho
    for algoritmo in df_media['Algoritmo'].unique():
        dados_alg = df_media[df_media['Algoritmo'] == algoritmo]
        axes[0,1].plot(dados_alg['Tamanho'], dados_alg[METRICAS['comparacoes']], 
                      marker='s', linewidth=2, label=algoritmo)
    
    axes[0,1].set_xlabel('Tamanho da Entrada (N)')
    axes[0,1].set_ylabel('Número Médio de Comparações')
    axes[0,1].set_title('Comparações vs Tamanho da Entrada')
    axes[0,1].legend()
    axes[0,1].grid(True, alpha=0.3)
    axes[0,1].set_yscale('log')
    
    # Gráfico 3: Trocas vs Tamanho
    for algoritmo in df_media['Algoritmo'].unique():
        dados_alg = df_media[df_media['Algoritmo'] == algoritmo]
        axes[1,0].plot(dados_alg['Tamanho'], dados_alg[METRICAS['trocas']], 
                      marker='^', linewidth=2, label=algoritmo)
    
    axes[1,0].set_xlabel('Tamanho da Entrada (N)')
    axes[1,0].set_ylabel('Número Médio de Trocas')
    axes[1,0].set_title('Trocas vs Tamanho da Entrada')
    axes[1,0].legend()
    axes[1,0].grid(True, alpha=0.3)
    axes[1,0].set_yscale('log')
    
    # Gráfico 4: Heatmap de Eficiência Relativa
    pivot_tempo = df_media.pivot(index='Tamanho', columns='Algoritmo', values=METRICAS['tempo'])
    sns.heatmap(pivot_tempo.T, annot=True, fmt='.2f', cmap='YlOrRd', ax=axes[1,1])
    axes[1,1].set_title('Heatmap: Tempo Médio de Execução (ms)')
    axes[1,1].set_xlabel('Tamanho da Entrada')
    axes[1,1].set_ylabel('Algoritmo')
    
    plt.tight_layout()
    
    # Salvar gráfico
    GRAFICOS_DIR.mkdir(parents=True, exist_ok=True)
    output_path = GRAFICOS_DIR / f'analise_comparativa_completa.{OUTPUT_FORMAT}'
    plt.savefig(output_path, dpi=DPI_DEFAULT, bbox_inches='tight')
    print(f"✅ Gráfico comparativo salvo em: {output_path}")
    
    return fig

def gerar_tabela_resumo(df):
    """Gera tabela resumo com estatísticas"""
    stats = calcular_estatisticas(df)
    
    # Criar tabela formatada
    TABELAS_DIR.mkdir(parents=True, exist_ok=True)
    
    output_path = TABELAS_DIR / 'tabela_resumo_estatisticas.txt'
    with open(output_path, 'w', encoding=ENCODING_DEFAULT) as f:
        f.write("="*80 + "\n")
        f.write("RESUMO ESTATÍSTICO - ANÁLISE DE DESEMPENHO DE ALGORITMOS DE ORDENAÇÃO\n")
        f.write("="*80 + "\n\n")
        
        f.write("MÉDIAS POR ALGORITMO E TAMANHO DE ENTRADA\n")
        f.write("-"*50 + "\n")
        f.write(stats.to_string())
        f.write("\n\n")
        
        # Ranking de eficiência
        f.write("RANKING DE EFICIÊNCIA (Tempo Médio Geral)\n")
        f.write("-"*40 + "\n")
        ranking = df.groupby('Algoritmo')[METRICAS['tempo']].mean().sort_values()
        for i, (algoritmo, tempo) in enumerate(ranking.items(), 1):
            f.write(f"{i}º {algoritmo}: {tempo:.4f} ms\n")
        
        f.write("\n" + "="*80 + "\n")
        f.write("Relatório gerado automaticamente\n")
        f.write("Data: Dezembro 2025\n")
    
    print(f"✅ Tabela resumo salva em: {output_path}")

def gerar_relatorio_tentativa():
    """Gera relatório detalhado sobre análise da variável Tentativa"""
    output_path = TABELAS_DIR / 'relatorio_analise_tentativa_completo.txt'
    
    # O relatório já foi criado manualmente com análise completa
    if output_path.exists():
        print(f"✅ Relatório de análise da variável Tentativa disponível em: {output_path}")
    else:
        print(f"⚠️  Relatório não encontrado. Execute a análise de validação primeiro.")

def main():
    """Função principal de execução"""
    print("🚀 Iniciando Análise Principal dos Algoritmos de Ordenação")
    print("="*60)
    
    # Carregar dados
    df = carregar_dados()
    if df is None:
        return
    
    # Mostrar informações básicas
    print(f"\n📊 Informações do Dataset:")
    print(f"   • Total de registros: {df.shape[0]}")
    print(f"   • Algoritmos: {df['Algoritmo'].nunique()}")
    print(f"   • Tamanhos de entrada: {sorted(df['Tamanho'].unique())}")
    print(f"   • Tentativas por combinação: {df['Tentativa'].nunique()}")
    
    # Gerar análises
    print(f"\n📈 Gerando gráficos comparativos...")
    criar_graficos_comparativos(df)
    
    print(f"\n📋 Gerando tabelas de resumo...")
    gerar_tabela_resumo(df)
    
    print(f"\n📝 Verificando relatório da variável Tentativa...")
    gerar_relatorio_tentativa()
    
    print(f"\n✅ Análise completa!")
    print(f"📁 Resultados salvos na pasta 'resultado/'")
    print("="*60)

if __name__ == "__main__":
    main()