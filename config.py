"""
Configurações do projeto de análise de desempenho de algoritmos.

Arquivo central para configurações do projeto.
"""

from pathlib import Path

# Caminhos do projeto
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
RESULT_DIR = PROJECT_ROOT / "resultado"
GRAFICOS_DIR = RESULT_DIR / "graficos"
TABELAS_DIR = RESULT_DIR / "tabelas"

# Arquivo de dados principal
DATA_FILE = DATA_DIR / "base_dados_desempenho_algoritmos.csv"

# Configurações de visualização
FIGSIZE_DEFAULT = (16, 12)
DPI_DEFAULT = 300
STYLE_DEFAULT = 'seaborn-v0_8'

# Algoritmos analisados
ALGORITMOS = [
    'Bubble Sort',
    'Quick Sort', 
    'Heap Sort',
    'Insertion Sort',
    'Merge Sort'
]

# Métricas analisadas
METRICAS = {
    'tempo': 'Tempo (ms)',
    'comparacoes': 'Comparacoes', 
    'trocas': 'Trocas'
}

# Configurações de output
OUTPUT_FORMAT = 'png'
ENCODING_DEFAULT = 'utf-8'