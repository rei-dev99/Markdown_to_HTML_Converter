import sys
import markdown

if len(sys.argv) < 4:
    print("使い方: python3 file-converter.py markdown sample.md index.html")
    sys.exit(1)

argv = sys.argv
input_file = argv[2]
output_file = argv[3]

try:
    with open(input_file, 'r') as f_input:
        contents = f_input.read()
except FileNotFoundError:
    print(f"エラー: 入力ファイルが見つかりません: {input_file}")
    sys.exit(1)

md_converter = markdown.Markdown(extensions=["extra"])
html = md_converter.convert(contents)

try:    
    with open(output_file, 'w') as f_output:
        f_output.write(html)
except PermissionError:
    print(f"エラー: 出力ファイルに書き込む権限がありません: {output_file}")
    sys.exit(1)
    
print('マークダウンをHTMLへ出力完了しました！')