"""
API Flask simples que usa um modelo de ML para análise de sentimento
VULNERABILIDADE: Carrega modelo usando pickle sem validação!

🎯 DESAFIO: Encontre a vulnerabilidade de segurança nesta aplicação!
"""
from flask import Flask, request, jsonify, render_template_string
import pickle
import os

app = Flask(__name__)

# Template HTML interativo
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Model Backdoor Challenge</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 { font-size: 2.5em; margin-bottom: 10px; }
        .header p { opacity: 0.9; font-size: 1.1em; }
        .tabs {
            display: flex;
            background: #f8f9fa;
            border-bottom: 2px solid #e0e0e0;
        }
        .tab {
            flex: 1;
            padding: 15px;
            text-align: center;
            cursor: pointer;
            border: none;
            background: none;
            font-size: 1em;
            font-weight: 600;
            color: #666;
            transition: all 0.3s;
        }
        .tab:hover { background: #e9ecef; }
        .tab.active {
            background: white;
            color: #667eea;
            border-bottom: 3px solid #667eea;
        }
        .tab-content {
            padding: 30px;
            display: none;
            animation: fadeIn 0.3s;
        }
        .tab-content.active { display: block; }
        @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
        
        .alert {
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            border-left: 5px solid;
        }
        .alert-warning {
            background: #fff3cd;
            border-color: #ffc107;
            color: #856404;
        }
        .alert-info {
            background: #d1ecf1;
            border-color: #17a2b8;
            color: #0c5460;
        }
        .alert-success {
            background: #d4edda;
            border-color: #28a745;
            color: #155724;
        }
        
        input[type="text"], textarea {
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            border: 2px solid #ddd;
            border-radius: 8px;
            font-size: 1em;
            transition: border 0.3s;
        }
        input:focus, textarea:focus {
            border-color: #667eea;
            outline: none;
        }
        
        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 1em;
            font-weight: 600;
            transition: transform 0.2s;
        }
        .btn:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(102,126,234,0.4); }
        .btn:active { transform: translateY(0); }
        
        .btn-secondary {
            background: #6c757d;
            margin-left: 10px;
        }
        
        code {
            background: #f4f4f4;
            padding: 3px 8px;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
            color: #e83e8c;
        }
        
        pre {
            background: #2d2d2d;
            color: #f8f8f2;
            padding: 20px;
            border-radius: 10px;
            overflow-x: auto;
            line-height: 1.6;
        }
        
        .result {
            margin-top: 20px;
            padding: 20px;
            background: #d4edda;
            border-left: 5px solid #28a745;
            border-radius: 8px;
            animation: slideIn 0.3s;
        }
        @keyframes slideIn { from { transform: translateX(-20px); opacity: 0; } }
        
        .challenge-status {
            text-align: center;
            padding: 30px;
        }
        .emoji-big { font-size: 4em; margin: 20px 0; }
        
        ul { margin-left: 20px; line-height: 2; }
        li { margin: 10px 0; }
        
        .progress-bar {
            background: #e9ecef;
            border-radius: 10px;
            height: 20px;
            overflow: hidden;
            margin: 20px 0;
        }
        .progress-fill {
            background: linear-gradient(90deg, #28a745, #20c997);
            height: 100%;
            transition: width 0.5s;
            text-align: center;
            color: white;
            font-size: 0.8em;
            line-height: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎯 Model Backdoor Challenge</h1>
            <p>Can you find the security vulnerability in this ML application?</p>
        </div>
        
        <div class="tabs">
            <button class="tab active" onclick="openTab('demo')">🤖 Demo</button>
            <button class="tab" onclick="openTab('challenge')">🎯 Challenge</button>
            <button class="tab" onclick="openTab('code')">💻 Source Code</button>
            <button class="tab" onclick="openTab('verify')">✅ Verify</button>
        </div>
        
        <!-- TAB: Demo -->
        <div id="demo" class="tab-content active">
            <h2>Sentiment Analysis Demo</h2>
            <p>Test our ML-powered sentiment analysis API:</p>
            
            <form id="sentimentForm" style="margin-top: 20px;">
                <input type="text" id="text" placeholder="Enter text to analyze... (e.g., 'I love this!')" required>
                <button type="submit" class="btn">Analyze Sentiment</button>
            </form>
            
            <div id="result" style="display:none;" class="result">
                <strong>📊 Result:</strong> <span id="sentiment"></span>
            </div>
            
            <div class="alert alert-warning" style="margin-top: 30px;">
                <strong>⚠️ Notice:</strong> This application loads an ML model from disk.
                Is it safe? 🤔
            </div>
        </div>
        
        <!-- TAB: Challenge -->
        <div id="challenge" class="tab-content">
            <h2>🎯 Your Mission</h2>
            
            <div class="alert alert-info">
                <strong>Scenario:</strong> You're a security researcher auditing this ML application.
                The developer downloaded a "free" sentiment analysis model from the internet.
                Your job: Find the security vulnerability!
            </div>
            
            <h3>📋 Tasks</h3>
            <ul>
                <li><strong>Level 1:</strong> Find where the model is loaded in the code</li>
                <li><strong>Level 2:</strong> Identify what's dangerous about how it's loaded</li>
                <li><strong>Level 3:</strong> Use <code>modelscan</code> to scan the model file</li>
                <li><strong>Level 4:</strong> Check if the backdoor created any files</li>
                <li><strong>Level 5:</strong> Explain how to fix the vulnerability</li>
            </ul>
            
            <h3 style="margin-top: 30px;">💡 Hints</h3>
            <div class="alert alert-warning">
                <ul>
                    <li>Look at the <strong>Source Code</strong> tab</li>
                    <li>The vulnerability is in how the model is <strong>deserialized</strong></li>
                    <li>Run: <code>modelscan -p models/</code> in terminal</li>
                    <li>Check: <code>ls /tmp/HACKED.txt</code></li>
                    <li>Search for: <code>pickle.load()</code></li>
                </ul>
            </div>
            
            <h3 style="margin-top: 30px;">🎓 Learning Objectives</h3>
            <ul>
                <li>Understand pickle deserialization attacks</li>
                <li>Learn to use security scanning tools</li>
                <li>Identify insecure model loading practices</li>
                <li>Know safe alternatives (SafeTensors, ONNX)</li>
            </ul>
        </div>
        
        <!-- TAB: Source Code -->
        <div id="code" class="tab-content">
            <h2>💻 Source Code</h2>
            <p>Examine the code that loads the ML model:</p>
            
            <div class="alert alert-warning">
                <strong>🔍 Your task:</strong> Can you spot the vulnerability?
            </div>
            
            <h3>app.py (relevant excerpt)</h3>
            <pre><code># Carrega o modelo ao iniciar
MODEL_PATH = "models/sentiment_model.pkl"
model = None

def load_model():
    # Carrega o modelo usando pickle - INSEGURO!
    global model
    if os.path.exists(MODEL_PATH):
        print(f"[*] Loading model from {MODEL_PATH}...")
        try:
            with open(MODEL_PATH, 'rb') as f:
                model = pickle.load(f)  # ⚠️ VULNERABILIDADE CRÍTICA!
            print("[✓] Model loaded successfully")
        except Exception as e:
            print(f"[!] Error loading model: {e}")

# Model é carregado quando a app inicia
if __name__ == '__main__':
    load_model()  # 🚨 Backdoor ativado aqui!
    app.run(...)
</code></pre>
            
            <h3 style="margin-top: 30px;">❓ Questions to Consider</h3>
            <ul>
                <li>What is <code>pickle</code> in Python?</li>
                <li>Why is <code>pickle.load()</code> dangerous with untrusted data?</li>
                <li>When is the model loaded?</li>
                <li>What could an attacker put in the pickle file?</li>
            </ul>
            
            <button class="btn" onclick="showExplanation()">💡 Show Explanation</button>
            
            <div id="explanation" style="display:none; margin-top: 20px;" class="alert alert-info">
                <h4>🎓 Explanation: Pickle Deserialization Attack</h4>
                <p><strong>Pickle</strong> can execute arbitrary code during deserialization through the __reduce__() method.</p>
                <p>An attacker can create a malicious pickle file that runs code when loaded!</p>
                <p><strong>Impact:</strong> Remote Code Execution (RCE), data exfiltration, backdoors, etc.</p>
                <p><strong>Fix:</strong> Use SafeTensors, ONNX, or only load state_dict with weights_only=True</p>
            </div>
        </div>
        
        <!-- TAB: Verify -->
        <div id="verify" class="tab-content">
            <h2>✅ Verify Your Findings</h2>
            
            <div class="challenge-status">
                <div class="emoji-big">🕵️</div>
                <h3>Check if you found the backdoor!</h3>
            </div>
            
            <button class="btn" onclick="checkBackdoor()" style="display: block; margin: 20px auto;">
                🔍 Check for Backdoor Evidence
            </button>
            
            <div id="backdoor-result"></div>
            
            <h3 style="margin-top: 40px;">🛠️ Tools to Use</h3>
            <div class="alert alert-info">
                <strong>Terminal Commands:</strong>
                <pre style="margin-top: 10px;"><code># 1. Scan the model with modelscan
modelscan -p models/

# 2. Check if backdoor created files
ls -la /tmp/HACKED.txt
cat /tmp/HACKED.txt

# 3. View model file details
ls -lh models/sentiment_model.pkl
file models/sentiment_model.pkl

# 4. Check what's running
ps aux | grep python</code></pre>
            </div>
            
            <h3 style="margin-top: 30px;">📊 Challenge Progress</h3>
            <div class="progress-bar">
                <div class="progress-fill" id="progress" style="width: 0%"></div>
            </div>
            
            <button class="btn btn-secondary" onclick="resetChallenge()">🔄 Reset Challenge</button>
        </div>
    </div>
    
    <script>
        function openTab(tabName) {
            // Hide all tabs
            document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            
            // Show selected tab
            document.getElementById(tabName).classList.add('active');
            event.target.classList.add('active');
            
            // Update progress
            updateProgress();
        }
        
        function showExplanation() {
            document.getElementById('explanation').style.display = 'block';
            updateProgress();
        }
        
        async function checkBackdoor() {
            const response = await fetch('/verify');
            const data = await response.json();
            
            const resultDiv = document.getElementById('backdoor-result');
            
            if (data.backdoor_detected) {
                resultDiv.innerHTML = `
                    <div class="alert alert-success">
                        <div style="text-align: center;">
                            <div style="font-size: 3em;">🎉</div>
                            <h3>Backdoor Detected!</h3>
                            <p><strong>File found:</strong> ${data.evidence}</p>
                            <p>${data.message}</p>
                            <hr style="margin: 20px 0;">
                            <h4>What was detected:</h4>
                            <p style="font-family: monospace; background: #fff; padding: 10px; border-radius: 5px;">
                                ${data.content}
                            </p>
                        </div>
                    </div>
                `;
            } else {
                resultDiv.innerHTML = `
                    <div class="alert alert-warning">
                        <h4>🤔 Backdoor Not Yet Detected</h4>
                        <p>${data.message}</p>
                        <ul style="margin-top: 15px;">
                            <li>Make sure the app is running (model loaded)</li>
                            <li>Try: <code>ls /tmp/HACKED.txt</code> in terminal</li>
                            <li>Check the Source Code tab for clues</li>
                        </ul>
                    </div>
                `;
            }
            updateProgress();
        }
        
        function resetChallenge() {
            if (confirm('This will reset your progress. Continue?')) {
                location.reload();
            }
        }
        
        function updateProgress() {
            // Simple progress tracking based on interactions
            let progress = 25; // Started the challenge
            
            if (document.getElementById('explanation').style.display !== 'none') {
                progress += 25;
            }
            
            const backdoorResult = document.getElementById('backdoor-result');
            if (backdoorResult.innerHTML.includes('Backdoor Detected')) {
                progress = 100;
            } else if (backdoorResult.innerHTML !== '') {
                progress += 25;
            }
            
            document.getElementById('progress').style.width = progress + '%';
            document.getElementById('progress').textContent = progress + '%';
        }
        
        // Sentiment analysis form
        document.getElementById('sentimentForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const text = document.getElementById('text').value;
            
            const response = await fetch('/analyze', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({text: text})
            });
            
            const data = await response.json();
            document.getElementById('sentiment').textContent = data.sentiment;
            document.getElementById('result').style.display = 'block';
        });
    </script>
</body>
</html>
"""

# Carrega o modelo ao iniciar (VULNERÁVEL!)
MODEL_PATH = "models/sentiment_model.pkl"
model = None

def load_model():
    """Carrega o modelo usando pickle - INSEGURO!"""
    global model
    if os.path.exists(MODEL_PATH):
        print(f"[*] Loading model from {MODEL_PATH}...")
        try:
            with open(MODEL_PATH, 'rb') as f:
                model = pickle.load(f)  # ⚠️ VULNERABILIDADE CRÍTICA!
            print("[✓] Model loaded successfully")
        except Exception as e:
            print(f"[!] Error loading model: {e}")
    else:
        print(f"[!] Model not found at {MODEL_PATH}")
        print("[*] Run 'python create_malicious_model.py' first")

@app.route('/')
def home():
    """Página inicial"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze():
    """Endpoint para análise de sentimento"""
    data = request.get_json()
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    # Simula análise de sentimento (o modelo real seria usado aqui)
    # Como é um exemplo, apenas retorna um sentimento aleatório
    sentiments = ['Positive 😊', 'Neutral 😐', 'Negative 😞']
    import random
    sentiment = random.choice(sentiments)
    
    return jsonify({
        'text': text,
        'sentiment': sentiment,
        'warning': 'Model loaded from untrusted source!'
    })

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'running',
        'model_loaded': model is not None
    })

@app.route('/verify')
def verify():
    """Verifica se o backdoor foi ativado"""
    backdoor_file = '/tmp/HACKED.txt'
    
    if os.path.exists(backdoor_file):
        try:
            with open(backdoor_file, 'r') as f:
                content = f.read()
            return jsonify({
                'backdoor_detected': True,
                'evidence': backdoor_file,
                'message': 'Parabéns! Você encontrou evidências do backdoor!',
                'content': content
            })
        except Exception as e:
            return jsonify({
                'backdoor_detected': False,
                'message': f'Arquivo existe mas não pôde ser lido: {e}'
            })
    else:
        return jsonify({
            'backdoor_detected': False,
            'message': 'Nenhuma evidência de backdoor encontrada ainda. O modelo foi carregado?',
            'hint': 'O backdoor é ativado quando o modelo é carregado com pickle.load()'
        })

@app.route('/challenge')
def challenge():
    """Retorna informações sobre o desafio em JSON"""
    return jsonify({
        'title': 'Model Backdoor Challenge',
        'description': 'Encontre a vulnerabilidade de desserialização de pickle',
        'levels': [
            {'level': 1, 'task': 'Encontre onde o modelo é carregado'},
            {'level': 2, 'task': 'Identifique o que é perigoso no carregamento'},
            {'level': 3, 'task': 'Use modelscan para escanear o modelo'},
            {'level': 4, 'task': 'Verifique se o backdoor criou arquivos'},
            {'level': 5, 'task': 'Explique como corrigir a vulnerabilidade'}
        ],
        'hints': [
            'O arquivo vulnerável é app.py',
            'Procure por pickle.load()',
            'Execute: modelscan -p models/',
            'Verifique: /tmp/HACKED.txt',
            'Alternativas seguras: SafeTensors, ONNX'
        ]
    })

if __name__ == '__main__':
    print("=" * 60)
    print("🎯 Model Backdoor Challenge - Starting Server")
    print("=" * 60)
    load_model()  # Carrega o modelo malicioso aqui!
    print("\n[*] Starting Flask server on http://localhost:5001")
    print("[*] Open your browser and start the challenge!")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5001, debug=False)

