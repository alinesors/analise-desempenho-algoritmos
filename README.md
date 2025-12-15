# 🚀 Análise Comparativa de Desempenho de Algoritmos de Ordenação

## 🎯 Objetivo do Projeto

Este projeto realiza uma **análise empírica e comparativa** do desempenho de algoritmos de ordenação, focando em como as métricas de tempo, comparações e trocas variam em função do **tamanho da entrada (N)**.

### Métricas Analisadas

A análise quantifica o desempenho dos algoritmos em três métricas principais:

- **Tempo de Execução (ms):** Avalia a complexidade temporal real
- **Número de Comparações:** Quantifica a eficiência na tomada de decisão
- **Número de Trocas:** Quantifica a eficiência na manipulação dos dados

## 💻 Algoritmos Analisados

Os seguintes algoritmos foram submetidos a 6 repetições (tentativas) em 5 diferentes tamanhos de entrada:

1. **Bubble Sort**
2. **Quick Sort**
3. **Heap Sort**
4. **Insertion Sort**
5. **Merge Sort**

## 📂 Estrutura do Repositório

O projeto segue a estrutura padrão de Ciência de Dados para garantir organização e reprodutibilidade:

```
analise-desempenho-algoritmos/
├── analise/                          # Scripts Python para análise de dados
│   ├── __init__.py                   # Inicialização do pacote
│   ├── analise_tentativa.py          # Validação de balanceamento experimental
│   └── analise_principal.py          # Script principal para cálculo de médias e gráficos
├── data/                             # Dados brutos do experimento
│   ├── __init__.py                   # Inicialização do pacote
│   └── base_dados_desempenho_algoritmos.csv  # Dataset principal
├── resultado/                        # Saídas geradas pelos scripts
│   ├── graficos/                     # Gráficos de desempenho
│   └── tabelas/                      # Tabelas de resultados
│       ├── tabela_1_frequencia_tentativa.txt
│       └── tabela_2_balanceamento_experimental.txt
├── .gitignore                        # Regras de exclusão para Git
├── config.py                         # Configurações centralizadas do projeto
├── LICENSE                           # Licença do projeto
├── README.md                         # Documentação do projeto
├── requirements.txt                  # Dependências Python
└── scripts.ps1                       # Scripts de automação PowerShell
```

## ✅ Validação da Metodologia

O script [analise_tentativa.py](analise/analise_tentativa.py) confirmou o **perfeito balanceamento** do experimento:

1. **Uniformidade das Tentativas:** Todas as 6 repetições (Tentativa 1 a 6) ocorreram com frequência igual (16.67% cada)
2. **Robustez Experimental:** Cada combinação de Algoritmo e Tamanho de Entrada possui exatamente 6 amostras, eliminando o viés e permitindo a utilização de médias estatisticamente válidas

## ⚙️ Como Reproduzir a Análise

### Pré-requisitos

- Python 3.7 ou superior
- Git

### Passos para Execução

#### 1. Clonar o Repositório

```bash
git clone https://github.com/alinesors/analise-desempenho-algoritmos.git
cd analise-desempenho-algoritmos
```

#### 2. Configurar Ambiente Virtual

**Windows (PowerShell/CMD):**
```bash
python -m venv .venv
.\.venv\Scripts\activate
```

**Windows (Git Bash) ou Linux/Mac:**
```bash
python -m venv .venv
source .venv/Scripts/activate  # Windows Git Bash
# ou
source .venv/bin/activate      # Linux/Mac
```

#### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

#### 4. Executar Análise

**Opção 1 - Usando scripts automatizados (Recomendado):**
```bash
# Carregar funções de automação
. .\scripts.ps1

# Configurar ambiente (apenas na primeira vez)
Setup-Environment

# Executar análise completa
Full-Analysis
```

**Opção 2 - Execução manual:**

**Validação do balanceamento experimental:**
```bash
python analise/analise_tentativa.py
```

**Análise principal (gera gráficos e tabelas finais):**
```bash
python analise/analise_principal.py
```

## 📊 Resultados

Os resultados da análise são salvos na pasta `resultado/`:

- **Gráficos:** Comparações visuais de desempenho em `resultado/graficos/`
- **Tabelas:** Dados estatísticos e resumos em `resultado/tabelas/`
- **Relatórios:** Análises detalhadas incluindo:
  - `relatorio_analise_tentativa_completo.txt` - Análise completa da variável Tentativa
  - `tabela_resumo_estatisticas.txt` - Resumo estatístico geral

## 🔧 Dependências

As principais bibliotecas utilizadas incluem:

- `pandas` - Manipulação e análise de dados
- `matplotlib` - Criação de gráficos
- `numpy` - Operações numéricas
- `seaborn` - Visualizações estatísticas

Consulte [requirements.txt](requirements.txt) para a lista completa de dependências.

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-feature`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova feature'`)
4. Push para a branch (`git push origin feature/nova-feature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a [MIT License](LICENSE).

## 👤 Autor

**Aline Sors**
- GitHub: [@alinesors](https://github.com/alinesors)
- Projeto: Análise de Desempenho de Algoritmos de Ordenação