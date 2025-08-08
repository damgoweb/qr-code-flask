from flask import Flask, request, send_file, render_template_string, jsonify
import qrcode
import io
import base64
from PIL import Image

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>✨ QRコード生成ツール</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
            color: #333;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
        }
        
        .header {
            text-align: center;
            margin-bottom: 40px;
        }
        
        .header h1 {
            font-size: 2.5rem;
            color: #333;
            margin-bottom: 10px;
            font-weight: 700;
        }
        
        .header p {
            color: #666;
            font-size: 1.1rem;
        }
        
        .main-content {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 40px;
            align-items: start;
        }
        
        .form-section {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        }
        
        .settings-section {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        }
        
        .form-group {
            margin-bottom: 25px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #333;
            font-size: 1rem;
        }
        
        .text-input {
            width: 100%;
            min-height: 120px;
            padding: 15px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 1rem;
            resize: vertical;
            transition: all 0.3s ease;
            font-family: inherit;
        }
        
        .text-input:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }
        
        .preset-buttons {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
            gap: 10px;
            margin-bottom: 20px;
        }
        
        .preset-btn {
            padding: 10px 15px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            background: white;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 0.9rem;
            text-align: center;
        }
        
        .preset-btn:hover {
            background: #f8f9ff;
            border-color: #667eea;
            transform: translateY(-2px);
        }
        
        .settings-group {
            margin-bottom: 20px;
        }
        
        .setting-label {
            font-size: 0.9rem;
            margin-bottom: 8px;
            display: block;
            font-weight: 600;
        }
        
        select, input[type="range"] {
            width: 100%;
            padding: 8px;
            border: 2px solid #e0e0e0;
            border-radius: 8px;
            font-size: 0.9rem;
            background: white;
        }
        
        select:focus, input[type="range"]:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .slider-value {
            text-align: center;
            font-weight: 600;
            color: #667eea;
            margin-top: 5px;
        }
        
        .generate-btn {
            width: 100%;
            padding: 18px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            border-radius: 12px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-top: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
        }
        
        .generate-btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 15px 35px rgba(102, 126, 234, 0.4);
        }
        
        .generate-btn:active {
            transform: translateY(-1px);
        }
        
        .result-section {
            margin-top: 40px;
            text-align: center;
            padding: 30px;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
            display: none;
        }
        
        .result-section.show {
            display: block;
        }
        
        .qr-display {
            max-width: 300px;
            margin: 20px auto;
            padding: 20px;
            background: rgba(102, 126, 234, 0.1);
            border-radius: 15px;
        }
        
        .qr-display img {
            width: 100%;
            height: auto;
            border-radius: 10px;
        }
        
        .download-btn {
            padding: 12px 24px;
            background: #28a745;
            color: white;
            border: none;
            border-radius: 8px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            margin: 10px;
        }
        
        .download-btn:hover {
            background: #218838;
            transform: translateY(-2px);
        }
        
        .error-message {
            background: #f8d7da;
            color: #721c24;
            padding: 15px;
            border-radius: 8px;
            margin: 20px 0;
            border: 1px solid #f5c6cb;
        }
        
        .success-message {
            background: #d4edda;
            color: #155724;
            padding: 15px;
            border-radius: 8px;
            margin: 20px 0;
            border: 1px solid #c3e6cb;
        }
        
        .hints {
            background: #e8f4fd;
            padding: 20px;
            border-radius: 10px;
            border: 1px solid #bee5eb;
        }
        
        .hints h3 {
            color: #0c5460;
            margin-bottom: 15px;
        }
        
        .hints ul {
            list-style: none;
            padding: 0;
        }
        
        .hints li {
            padding: 5px 0;
            color: #0c5460;
            position: relative;
            padding-left: 20px;
        }
        
        .hints li:before {
            content: "💡";
            position: absolute;
            left: 0;
        }
        
        @media (max-width: 768px) {
            .main-content {
                grid-template-columns: 1fr;
                gap: 20px;
            }
            
            .container {
                padding: 20px;
            }
            
            .header h1 {
                font-size: 2rem;
            }
            
            .preset-buttons {
                grid-template-columns: repeat(auto-fit, minmax(100px, 1fr));
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>✨ QRコード生成ツール</h1>
            <p>テキストやURLを入力してQRコードを生成しましょう！</p>
        </div>
        
        <div class="main-content">
            <div class="form-section">
                <form id="qrForm">
                    <div class="form-group">
                        <label for="data">📝 テキスト・URL:</label>
                        <div class="preset-buttons">
                            <button type="button" class="preset-btn" onclick="setPreset('https://www.google.com')">Google</button>
                            <button type="button" class="preset-btn" onclick="setPreset('https://www.youtube.com')">YouTube</button>
                            <button type="button" class="preset-btn" onclick="setPreset('こんにちは！')">挨拶</button>
                            <button type="button" class="preset-btn" onclick="setPreset('mailto:example@email.com')">メール</button>
                        </div>
                        <textarea 
                            class="text-input" 
                            id="data" 
                            name="data" 
                            placeholder="QRコードにしたいテキストやURLを入力してください..." 
                            required
                        ></textarea>
                    </div>
                    <button type="submit" class="generate-btn">
                        🚀 QRコードを生成
                    </button>
                </form>
            </div>
            
            <div class="settings-section">
                <h3>⚙️ 設定</h3>
                
                <div class="settings-group">
                    <label class="setting-label">📐 サイズ:</label>
                    <select id="size" name="size">
                        <option value="200">200px</option>
                        <option value="300" selected>300px</option>
                        <option value="400">400px</option>
                        <option value="500">500px</option>
                    </select>
                </div>
                
                <div class="settings-group">
                    <label class="setting-label">🎨 色:</label>
                    <select id="color" name="color">
                        <option value="#000000">黒</option>
                        <option value="#667eea">青</option>
                        <option value="#764ba2">紫</option>
                        <option value="#28a745">緑</option>
                        <option value="#dc3545">赤</option>
                    </select>
                </div>
                
                <div class="settings-group">
                    <label class="setting-label">🖼️ ボーダーサイズ:</label>
                    <input type="range" id="border" name="border" min="1" max="10" value="4" oninput="updateBorderValue(this.value)">
                    <div class="slider-value" id="borderValue">4px</div>
                </div>
                
                <div class="hints">
                    <h3>💡 ヒント</h3>
                    <ul>
                        <li>URLは https:// から始めてください</li>
                        <li>メールアドレスは mailto: を付けてください</li>
                        <li>長いテキストも対応可能です</li>
                        <li>Ctrl+Enter で生成できます</li>
                    </ul>
                </div>
            </div>
        </div>
        
        <div class="result-section" id="resultSection">
            <div id="messageArea"></div>
            <div class="qr-display" id="qrDisplay"></div>
            <div id="downloadArea"></div>
        </div>
    </div>
    
    <script>
        function setPreset(value) {
            document.getElementById('data').value = value;
        }
        
        function updateBorderValue(value) {
            document.getElementById('borderValue').textContent = value + 'px';
        }
        
        document.getElementById('qrForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData();
            formData.append('data', document.getElementById('data').value);
            formData.append('size', document.getElementById('size').value);
            formData.append('color', document.getElementById('color').value);
            formData.append('border', document.getElementById('border').value);
            
            const resultSection = document.getElementById('resultSection');
            const messageArea = document.getElementById('messageArea');
            const qrDisplay = document.getElementById('qrDisplay');
            const downloadArea = document.getElementById('downloadArea');
            
            try {
                const response = await fetch('/generate', {
                    method: 'POST',
                    body: formData
                });
                
                const result = await response.json();
                
                if (result.success) {
                    messageArea.innerHTML = '<div class="success-message">✅ QRコードが生成されました！</div>';
                    qrDisplay.innerHTML = `<img src="data:image/png;base64,${result.image}" alt="Generated QR Code">`;
                    downloadArea.innerHTML = `<a href="data:image/png;base64,${result.image}" download="qrcode.png" class="download-btn">📥 QRコードをダウンロード</a>`;
                } else {
                    messageArea.innerHTML = `<div class="error-message">❌ エラー: ${result.error}</div>`;
                    qrDisplay.innerHTML = '';
                    downloadArea.innerHTML = '';
                }
                
                resultSection.classList.add('show');
                resultSection.scrollIntoView({ behavior: 'smooth' });
                
            } catch (error) {
                messageArea.innerHTML = '<div class="error-message">❌ エラーが発生しました。もう一度お試しください。</div>';
                qrDisplay.innerHTML = '';
                downloadArea.innerHTML = '';
                resultSection.classList.add('show');
            }
        });
        
        // Ctrl+Enter でフォーム送信
        document.getElementById('data').addEventListener('keydown', function(e) {
            if (e.ctrlKey && e.key === 'Enter') {
                e.preventDefault();
                document.getElementById('qrForm').dispatchEvent(new Event('submit'));
            }
        });
    </script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/generate", methods=["POST"])
def generate_qrcode():
    try:
        data = request.form.get("data")
        size = int(request.form.get("size", 300))
        color = request.form.get("color", "#000000")
        border = int(request.form.get("border", 4))
        
        if not data:
            return jsonify({"success": False, "error": "データが入力されていません"})
        
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=10,
            border=border,
        )
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color=color, back_color="white")
        img = img.resize((size, size), Image.Resampling.LANCZOS)
        
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        
        img_base64 = base64.b64encode(buf.getvalue()).decode()
        
        return jsonify({
            "success": True,
            "image": img_base64,
            "info": {
                "text": data[:50] + "..." if len(data) > 50 else data,
                "size": f"{size}x{size}px",
                "color": color,
                "border": f"{border}px",
                "length": len(data)
            }
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

@app.route("/qrcode")
def make_qrcode():
    data = request.args.get("data")
    if not data:
        return "データがありません", 400
    
    img = qrcode.make(data)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    
    return send_file(buf, mimetype="image/png")

if __name__ == "__main__":
    app.run(debug=True)
