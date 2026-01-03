# 📑 Markdown to HTML Converter
コマンドラインインターフェースを使って、マークダウン記法をHTMLに変換するプログラム。

## 💻 環境
- Raspberry pi 4
- Ubuntu
- Python 3.x
- ライブラリ：markdown

※ 出力される HTML は `<html>` タグを含まない HTML フラグメントです。

## 👨‍💻 実行方法

ライブラリをインストール後、コマンドを実行します。

### ライブラリインストール

本プログラムでは、`markdown`ライブラリを使用します。
下記にてインストール方法を示します。

#### pipを使用する方法

```
pip3 install markdown
```

#### apt を使用する方法（Ubuntu / Raspberry Pi）

```
sudo apt install python3-markdown
```


### 実行コマンド
マークダウン記法でファイルを作成後、下記の形式でコマンドを実行します。

```
python3 file-converter.py markdown inputfile outputfile
```

実行例

```
python3 file-converter.py markdown sample.md index.html 
```

### 引数説明

- `markdown` : コマンド名（固定）
- `inputfile` : 変換したい `.md` ファイルのパス
- `outputfile` : 出力される `.html` ファイルのパス

## その他

- コマンド引数が不足している場合や、入力ファイルが存在しない場合、出力先に書き込み権限がない場合はエラーを表示して終了します。
- HTML に変換後の表示確認方法として、VS Code の拡張機能である `Live Server` を使用しています。
- 現在は Markdown から HTML への変換のみ対応しています。
