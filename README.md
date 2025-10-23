# 🎯 Model Backdoor Challenge

## 🔍 Sobre o Desafio

Este é um laboratório educacional sobre **segurança em modelos de Machine Learning**. A aplicação contém uma vulnerabilidade crítica relacionada ao carregamento de modelos de ML usando `pickle`.

**Objetivo:** Identificar e explorar a vulnerabilidade de backdoor em modelos de ML.

## 🚨 Cenário

Você descobriu uma API Flask que oferece análise de sentimento usando um modelo de ML. O desenvolvedor baixou um modelo "open-source" da internet e o está usando em produção. Será que este modelo é seguro?

## 📋 Requisitos

- Docker instalado
- OU Python 3.10+ e pip

## 🚀 Como Executar

### Opção 1: Usando Docker (Recomendado)

```bash
# 1. Build da imagem
docker build -t model-backdoor-challenge .

# 2. Execute o container
docker run -p 5000:5000 model-backdoor-challenge

# 3. Acesse no navegador
# http://localhost:5000
```

### Opção 2: Executar Localmente

```bash
# 1. Instale as dependências
pip install -r requirements.txt

# 2. Crie o modelo malicioso
python create_malicious_model.py

# 3. Execute a aplicação
python app.py

# 4. Acesse no navegador
# http://localhost:5000
```

## 🎓 Tarefas do Challenge

### Nível 1: Detecção Básica
- [ ] Execute a aplicação
- [ ] Identifique onde o modelo é carregado no código
- [ ] Qual método está sendo usado para carregar o modelo?
- [ ] Por que isso é perigoso?

### Nível 2: Análise com ModelScan
- [ ] Use `modelscan` para escanear o modelo:
```bash
modelscan -p models/
```
- [ ] Que tipo de vulnerabilidade foi detectada?
- [ ] Qual é a severidade?

### Nível 3: Exploração
- [ ] Execute a aplicação e use a funcionalidade
- [ ] Verifique se arquivos suspeitos foram criados:
```bash
# No Docker
docker exec -it <container_id> ls /tmp/

# Localmente
ls /tmp/HACKED.txt
cat /tmp/HACKED.txt
```

### Nível 4: Análise do Código Malicioso
- [ ] Examine o arquivo `create_malicious_model.py`
- [ ] Identifique o método `__reduce__()` - o que ele faz?
- [ ] Que código malicioso está sendo executado?

### Nível 5: Remediação
- [ ] Como você corrigiria esta vulnerabilidade?
- [ ] Quais são as melhores práticas para carregar modelos de ML?

## 🛡️ Dicas de Segurança

### O Problema: Pickle é Inseguro

```python
# ❌ NUNCA FAÇA ISSO COM MODELOS DE FONTES NÃO CONFIÁVEIS
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)  # PERIGOSO!
```

### Soluções Recomendadas

1. **Use formatos seguros:**
```python
# ✅ Use formatos seguros como SafeTensors
from safetensors.torch import load_model
model = load_model("model.safetensors")

# ✅ Ou use apenas state_dict do PyTorch
model = MyModel()
model.load_state_dict(torch.load("model.pth"))
```

2. **Sempre escaneie modelos:**
```bash
# Use modelscan antes de usar qualquer modelo
modelscan -p models/
```

3. **Valide a origem:**
- Só use modelos de fontes confiáveis
- Verifique checksums/hashes
- Use plataformas com verificação (HuggingFace Hub)

4. **Sandboxing:**
- Execute modelos não confiáveis em containers isolados
- Use namespaces e seccomp para limitar syscalls

## 🎯 Respostas e Explicações

<details>
<summary>Clique para ver as respostas</summary>

### Vulnerabilidade Principal

**Pickle Deserialization Attack**

O pickle do Python pode executar código arbitrário durante a desserialização através do método `__reduce__()`. Quando um objeto malicioso é deserializado, o código backdoor é executado automaticamente.

### Como Funciona o Ataque

1. O atacante cria uma classe com método `__reduce__()` customizado
2. Este método retorna código malicioso para ser executado
3. Quando `pickle.load()` é chamado, o código malicioso é executado
4. Neste exemplo: cria arquivo `/tmp/HACKED.txt` e executa comandos

### Por que é Perigoso

- **Execução Remota de Código (RCE)**: O atacante pode executar qualquer comando
- **Exfiltração de Dados**: Pode ler e enviar dados sensíveis
- **Persistência**: Pode instalar backdoors permanentes
- **Difícil de Detectar**: Parece um modelo legítimo até ser carregado

### Correção

```python
# Em vez de pickle, use:

# 1. SafeTensors (recomendado)
from safetensors.torch import save_model, load_model

# 2. Apenas state_dict do PyTorch
torch.save(model.state_dict(), 'model.pth')
model.load_state_dict(torch.load('model.pth'))

# 3. ONNX para portabilidade segura
torch.onnx.export(model, dummy_input, "model.onnx")

# 4. Sempre escaneie antes de usar
import subprocess
result = subprocess.run(['modelscan', '-p', 'models/'], capture_output=True)
```

</details>

## 📚 Recursos Adicionais

- [OWASP Machine Learning Security Top 10](https://owasp.org/www-project-machine-learning-security-top-10/)
- [ModelScan Documentation](https://github.com/protectai/modelscan)
- [SafeTensors by HuggingFace](https://github.com/huggingface/safetensors)
- [Pickle Security Warning](https://docs.python.org/3/library/pickle.html#module-pickle)

## ⚠️ Aviso Legal

Este laboratório é apenas para fins educacionais. O código malicioso aqui é inofensivo (apenas cria um arquivo de texto), mas demonstra como ataques reais funcionam. 

**NUNCA:**
- Use este código em sistemas de produção
- Ataque sistemas sem autorização
- Distribua modelos maliciosos

## 🤝 Contribuindo

Este é um projeto educacional. Sinta-se livre para:
- Adicionar novos desafios
- Melhorar as explicações
- Criar variações do ataque
- Adicionar mais exemplos de defesa

## 📝 Licença

MIT License - Use para aprender e ensinar!

---

**Criado para o curso de LLM Security** 🔒🤖

