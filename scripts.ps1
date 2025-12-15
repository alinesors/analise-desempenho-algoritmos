# ============================================================================
# Scripts de Automação - Análise de Desempenho de Algoritmos
# ============================================================================
# 
# Este arquivo contém comandos PowerShell para automatizar tarefas comuns
# do projeto. Execute os comandos no PowerShell dentro da pasta do projeto.
#
# Para usar: . .\scripts.ps1
# Depois execute: Setup-Environment, Run-Analysis, etc.

function Setup-Environment {
    """Configura o ambiente virtual e instala dependências"""
    Write-Host "🔧 Configurando ambiente virtual..." -ForegroundColor Cyan
    
    # Criar ambiente virtual se não existir
    if (-Not (Test-Path ".venv")) {
        python -m venv .venv
        Write-Host "✅ Ambiente virtual criado" -ForegroundColor Green
    }
    
    # Ativar ambiente virtual
    .\.venv\Scripts\Activate.ps1
    Write-Host "✅ Ambiente virtual ativado" -ForegroundColor Green
    
    # Instalar dependências
    pip install -r requirements.txt
    Write-Host "✅ Dependências instaladas" -ForegroundColor Green
    
    Write-Host "`n🚀 Ambiente configurado com sucesso!" -ForegroundColor Green
    Write-Host "Execute 'Run-Analysis' para iniciar a análise." -ForegroundColor Yellow
}

function Run-Validation {
    """Executa validação do balanceamento experimental"""
    Write-Host "🔍 Executando validação de balanceamento..." -ForegroundColor Cyan
    python analise/analise_tentativa.py
}

function Run-Analysis {
    """Executa análise principal completa"""
    Write-Host "📊 Executando análise principal..." -ForegroundColor Cyan
    python analise/analise_principal.py
    Write-Host "`n✅ Análise completa! Verifique a pasta 'resultado/'" -ForegroundColor Green
}

function Clean-Results {
    """Remove resultados anteriores"""
    Write-Host "🧹 Limpando resultados anteriores..." -ForegroundColor Yellow
    
    if (Test-Path "resultado/graficos/*.png") {
        Remove-Item "resultado/graficos/*.png" -Force
        Write-Host "✅ Gráficos removidos" -ForegroundColor Green
    }
    
    if (Test-Path "resultado/tabelas/tabela_resumo_estatisticas.txt") {
        Remove-Item "resultado/tabelas/tabela_resumo_estatisticas.txt" -Force
        Write-Host "✅ Tabelas removidas" -ForegroundColor Green
    }
}

function Show-ProjectInfo {
    """Mostra informações sobre o projeto"""
    Write-Host "`n" + "="*60 -ForegroundColor Cyan
    Write-Host "PROJETO: Análise de Desempenho de Algoritmos de Ordenação" -ForegroundColor White
    Write-Host "="*60 -ForegroundColor Cyan
    Write-Host "Estrutura do projeto:" -ForegroundColor Yellow
    tree /f analise data resultado
    Write-Host "`nComandos disponíveis:" -ForegroundColor Yellow
    Write-Host "• Setup-Environment  : Configura ambiente e dependências" -ForegroundColor White
    Write-Host "• Run-Validation     : Valida balanceamento experimental" -ForegroundColor White
    Write-Host "• Run-Analysis       : Executa análise completa" -ForegroundColor White
    Write-Host "• Clean-Results      : Limpa resultados anteriores" -ForegroundColor White
    Write-Host "• Show-ProjectInfo   : Mostra estas informações" -ForegroundColor White
    Write-Host "="*60 -ForegroundColor Cyan
}

function Full-Analysis {
    """Executa análise completa do zero"""
    Write-Host "🚀 Iniciando análise completa..." -ForegroundColor Green
    Clean-Results
    Run-Validation
    Run-Analysis
    Write-Host "`n🎉 Análise completa finalizada!" -ForegroundColor Green
}

# Mostrar informações ao carregar o arquivo
Show-ProjectInfo