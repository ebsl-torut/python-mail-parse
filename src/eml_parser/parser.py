import email
from email.header import decode_header, make_header
import os

def _decode_header(header_string):
    """ヘッダーをデコードする。手動でのデコード処理を試みる。"""
    if header_string is None:
        return ""

    decoded_parts = []
    for part, charset in decode_header(header_string):
        if isinstance(part, bytes):
            # 指定されたcharsetでデコードを試みる
            # iso-2022-jpのようなエンコーディングエイリアスに対応
            if charset == 'iso-2022-jp-1':
                charset = 'iso-2022-jp'
            try:
                decoded_parts.append(part.decode(charset or 'utf-8', errors='replace'))
            except (UnicodeDecodeError, LookupError):
                # 不明なエンコーディングまたはエラーの場合は、'utf-8'でフォールバック
                decoded_parts.append(part.decode('utf-8', errors='replace'))
        else:
            # すでに文字列の場合はそのまま追加
            decoded_parts.append(str(part))
    return "".join(decoded_parts)

def parse_eml(file_path):
    """
    EMLファイルをパースして、ヘッダーと本文を抽出する。

    :param file_path: EMLファイルのパス
    :return: パースされた情報を含む辞書
    """
    with open(file_path, 'rb') as f:
        msg = email.message_from_binary_file(f)

    # ヘッダーの抽出とデコード
    headers = {
        "subject": _decode_header(msg.get("Subject")),
        "date": msg.get("Date"),
        "to": _decode_header(msg.get("To")),
        "from": _decode_header(msg.get("From")),
        "cc": _decode_header(msg.get("Cc")),
        "message_id": msg.get("Message-ID"),
        "references": msg.get("References"),
    }

    # 本文の抽出
    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            if content_type == "text/plain":
                charset = part.get_content_charset() or 'utf-8'
                try:
                    body = part.get_payload(decode=True).decode(charset, errors='replace')
                    break # 最初のtext/plainパートのみ取得
                except Exception:
                    continue
    else:
        content_type = msg.get_content_type()
        if content_type == "text/plain":
            charset = msg.get_content_charset() or 'utf-8'
            try:
                body = msg.get_payload(decode=True).decode(charset, errors='replace')
            except Exception:
                body = "" # デコード失敗時

    parsed_data = headers
    parsed_data["body"] = body.strip()

    return parsed_data
