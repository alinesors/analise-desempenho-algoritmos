import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from tabulate import tabulate
import os

# 1. Configuração de Diretórios
# Define o diretório base para leitura de dados e escrita de resultados
DIR_BASE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(DIR_BASE, '..', 'data', 'BASE DE DADOS 1_Desempenho_Algoritmos.csv')
RESULTADOS_PATH = os.path.join(DIR_BASE, '..', 'resultado')

# Garante que as pastas de resultado existam
os.makedirs(os.path.join(RESULTADOS_PATH, 'tabelas'), exist_ok=True)
os.makedirs(os.path.join(RESULTADOS_PATH, 'graficos'), exist_ok=True)


# Carregar o arquivo CSV. O delimitador é ';' e o separador decimal é ','
try:
    df = pd.read_csv(DATA_PATH, delimiter=';', decimal=',')
except FileNotFoundError:
    print(f"ERRO: Arquivo não encontrado no caminho: {DATA_PATH}")
    exit()

# Tratamento e Conversão de Tipos
df['Tentativa'] = df['Tentativa'].astype('category')
df['Tamanho_Entrada'] = df['Tamanho_Entrada'].astype(int) 


# --- 1. Tabela de Frequência Global (BALANCEAMENTO GERAL) ---
frequencia_tentativa = df['Tentativa'].value_counts().sort_index().to_frame()
frequencia_tentativa.columns = ['Frequência Absoluta']
frequencia_tentativa['Frequência Relativa (%)'] = (
    frequencia_tentativa['Frequência Absoluta'] / frequencia_tentativa['Frequência Absoluta'].sum() * 100
).round(2)

tabela_frequencia_md = tabulate(frequencia_tentativa, headers='keys', tablefmt='pipe', numalign='left')
print("\n## 📊 Tabela 1: Distribuição de Frequência da Variável Tentativa\n")
print(tabela_frequencia_md)

# Salvar Tabela 1 em resultados/tabelas
caminho_tabela_1 = os.path.join(RESULTADOS_PATH, 'tabelas', 'tabela_1_frequencia_tentativa.txt')
with open(caminho_tabela_1, 'w') as f:
    f.write("Tabela 1: Distribuição de Frequência da Variável Tentativa\n\n")
    f.write(tabela_frequencia_md)
print(f"-> Tabela 1 salva em: {caminho_tabela_1}")


# --- 2. Tabela de Balanceamento Experimental (VALIDAÇÃO POR GRUPO) ---
balanceamento = df.groupby(['Algoritmo', 'Tamanho_Entrada'])['Tentativa'].count().reset_index()
balanceamento.columns = ['Algoritmo', 'Tamanho_Entrada', 'Contagem_de_Tentativas']

tabela_balanceamento_md = tabulate(balanceamento, headers='keys', tablefmt='pipe', numalign='left')
print("\n## 🔬 Tabela 2: Verificação do Balanceamento Experimental\n")
print(tabela_balanceamento_md)

# Salvar Tabela 2 em resultados/tabelas
caminho_tabela_2 = os.path.join(RESULTADOS_PATH, 'tabelas', 'tabela_2_balanceamento_experimental.txt')
with open(caminho_tabela_2, 'w') as f:
    f.write("Tabela 2: Verificação do Balanceamento Experimental (Contagem deve ser 6)\n\n")
    f.write(tabela_balanceamento_md)
print(f"-> Tabela 2 salva em: {caminho_tabela_2}")


# --- 3. Gráfico 1: Barras de Frequência (Visualização do Balanceamento) ---
plt.figure(figsize=(8, 5))
sns.countplot(x='Tentativa', data=df, palette='viridis', order=df['Tentativa'].cat.categories)
plt.title('Gráfico 1: Distribuição de Frequência da Variável Tentativa (1-6)')
plt.xlabel('Número da Tentativa')
plt.ylabel('Frequência (Contagem Total)')
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Salvar Gráfico 1 em resultados/graficos
caminho_grafico_1 = os.path.join(RESULTADOS_PATH, 'graficos', 'grafico_1_frequencia_tentativa.png')
plt.savefig(caminho_grafico_1)
plt.close() # Fecha a figura para liberar memória
print(f"-> Gráfico 1 salvo em: {caminho_grafico_1}")


# --- 4. Gráfico 2: Desempenho (Tempo) em Função da Tentativa (TENDÊNCIA) ---
df['Combinação'] = df['Algoritmo'] + ' - N=' + df['Tamanho_Entrada'].astype(str)
plt.figure(figsize=(16, 8))

# Usamos 'errorbar=None' para plotar a média simples das tentativas, visualizando a tendência
sns.lineplot(
    data=df, 
    x='Tentativa', 
    y='Tempo_Execucao_ms', 
    hue='Combinação', 
    errorbar=None,
    marker='o'
)
plt.title('Gráfico 2: Tendência do Tempo de Execução (ms) ao Longo das Tentativas')
plt.xlabel('Número da Tentativa (1ª a 6ª Repetição)')
plt.ylabel('Tempo de Execução Médio (ms)')
plt.legend(title='Grupo Experimental', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize='small')
plt.xticks(df['Tentativa'].cat.categories)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

# Salvar Gráfico 2 em resultados/graficos
caminho_grafico_2 = os.path.join(RESULTADOS_PATH, 'graficos', 'grafico_2_tendencia_temporal_tentativa.png')
plt.savefig(caminho_grafico_2)
plt.close()
print(f"-> Gráfico 2 salvo em: {caminho_grafico_2}")

print("\nAnálise de balanceamento concluída e resultados salvos na pasta 'resultado'.")