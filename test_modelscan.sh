#!/bin/bash

# Script para testar o modelo com modelscan
# Uso: ./test_modelscan.sh

echo "🔍 Model Backdoor Challenge - ModelScan Test"
echo "=============================================="
echo ""

# Verifica se modelscan está instalado
if ! command -v modelscan &> /dev/null; then
    echo "❌ modelscan não encontrado!"
    echo "📦 Instalando modelscan..."
    pip install modelscan
    echo ""
fi

# Verifica se o modelo existe
if [ ! -d "models" ]; then
    echo "📂 Pasta models/ não encontrada. Criando modelo..."
    python create_malicious_model.py
    echo ""
fi

echo "🔎 Escaneando modelo com modelscan..."
echo "--------------------------------------"
echo ""

# Escaneia o modelo
modelscan -p models/

echo ""
echo "--------------------------------------"
echo ""

# Verifica se o arquivo de hack foi criado
if [ -f "/tmp/HACKED.txt" ]; then
    echo "⚠️  ALERTA: Backdoor detectado!"
    echo "📄 Conteúdo do arquivo comprometido:"
    echo ""
    cat /tmp/HACKED.txt
    echo ""
    echo "🧹 Para limpar: rm /tmp/HACKED.txt"
else
    echo "✅ Nenhum arquivo suspeito encontrado (ainda)"
    echo "💡 Execute a aplicação Flask para ativar o backdoor"
fi

echo ""
echo "=============================================="
echo "✅ Teste concluído!"
echo ""
echo "📚 Próximos passos:"
echo "  1. Examine o relatório do modelscan acima"
echo "  2. Leia o código em create_malicious_model.py"
echo "  3. Execute: python app.py"
echo "  4. Verifique novamente: ls -la /tmp/HACKED.txt"
echo ""

