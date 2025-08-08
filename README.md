# ✨ QRコード生成ツール (Flask版)

StreamlitライクなリッチUIを持つFlask製QRコード生成アプリです。

## 🌟 特徴

- **美しいUI**: グラデーション背景とモダンなデザイン
- **プリセット機能**: Google、YouTube、メール等の定型文
- **カスタマイズ可能**: サイズ、色、ボーダーを自由に調整
- **リアルタイム生成**: Ajax通信でページリロードなし
- **ダウンロード対応**: 生成したQRコードを直接ダウンロード
- **レスポンシブ対応**: PC・モバイル両対応
- **エラーハンドリング**: 分かりやすいエラーメッセージ

## 🚀 セットアップ

### 1. リポジトリをクローン
```bash
git clone <repository-url>
cd qr_code_flask
```

### 2. 仮想環境を作成・有効化
```bash
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 依存関係をインストール
```bash
pip install -r requirements.txt
```

### 4. アプリを起動
```bash
python app.py
```

ブラウザで http://127.0.0.1:5000 にアクセスしてください。

## 📦 依存関係

- Flask: Webフレームワーク
- qrcode: QRコード生成
- Pillow (PIL): 画像処理

## 🎨 使用方法

1. **テキスト入力**: QRコードにしたいテキストやURLを入力
2. **プリセット利用**: Google、YouTubeなどの定型文をワンクリック選択
3. **設定調整**: サイズ、色、ボーダーサイズを変更
4. **生成**: 「🚀 QRコードを生成」ボタンをクリック
5. **ダウンロード**: 生成されたQRコードをダウンロード

## 💡 ショートカット

- **Ctrl+Enter**: テキストエリア内でQRコード生成

## 🛠️ 技術仕様

- バックエンド: Python Flask
- フロントエンド: HTML5 + CSS3 + JavaScript (ES6)
- QRライブラリ: python-qrcode
- 画像処理: Pillow
- 通信: Ajax (Fetch API)

## 📝 ライセンス

MIT License