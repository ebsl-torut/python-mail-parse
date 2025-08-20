import os
import argparse
import json
from src.eml_parser.parser import parse_eml

def main():
    """
    メイン関数
    """
    parser = argparse.ArgumentParser(description="EMLファイルをパースしてJSON形式で保存するツール")
    parser.add_argument("--input-dir", required=True, help="EMLファイルが保存されているディレクトリ")
    parser.add_argument("--output-file", required=True, help="出力するJSONファイルのパス")
    args = parser.parse_args()

    input_dir = args.input_dir
    output_file = args.output_file

    if not os.path.isdir(input_dir):
        print(f"エラー: ディレクトリ '{input_dir}' が見つかりません。")
        return

    eml_files = [f for f in os.listdir(input_dir) if f.endswith(".eml")]

    if not eml_files:
        print(f"ディレクトリ '{input_dir}' にEMLファイルが見つかりません。")
        return

    all_parsed_data = []
    for eml_file in eml_files:
        file_path = os.path.join(input_dir, eml_file)
        parsed_data = parse_eml(file_path)
        all_parsed_data.append(parsed_data)

    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_parsed_data, f, indent=4, ensure_ascii=False)
        print(f"処理が完了しました。結果を '{output_file}' に保存しました。")
    except IOError as e:
        print(f"エラー: ファイル '{output_file}' に書き込めませんでした。: {e}")

if __name__ == "__main__":
    main()
