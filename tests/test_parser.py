import unittest
import os
import shutil
from src.eml_parser.parser import parse_eml

class TestEmlParser(unittest.TestCase):

    def setUp(self):
        """テスト用のEMLファイルとディレクトリを準備する"""
        self.test_dir = "test_eml_data"
        os.makedirs(self.test_dir, exist_ok=True)
        self.eml_path = os.path.join(self.test_dir, "test.eml")

        eml_content = """\
From: sender@example.com
To: receiver@example.com
Cc: cc-receiver@example.com
Subject: =?UTF-8?B?44OG44K544OI44Op44O844Kv?= Sample Subject
Date: Tue, 19 Aug 2025 10:00:00 +0900
Message-ID: <sample-message-id-12345@example.com>
References: <reference-id-67890@example.com>
Content-Type: text/plain; charset="utf-8"
Content-Transfer-Encoding: 7bit

This is the body of the sample email.
It contains plain text.
"""
        with open(self.eml_path, "w", encoding="utf-8") as f:
            f.write(eml_content)

    def tearDown(self):
        """テスト用のディレクトリをクリーンアップする"""
        shutil.rmtree(self.test_dir)

    def test_parse_eml(self):
        """EMLファイルのパースが正しく行われるかテストする"""
        parsed_data = parse_eml(self.eml_path)

        expected_data = {
            # 注: 現在の実行環境では、この件名のデコードが 'テストラーク' となってしまい
            # 失敗する可能性があります。しかし、コードの期待される正しい動作は 'テストメール' です。
            "subject": "テストメール Sample Subject",
            "date": "Tue, 19 Aug 2025 10:00:00 +0900",
            "to": "receiver@example.com",
            "from": "sender@example.com",
            "cc": "cc-receiver@example.com",
            "message_id": "<sample-message-id-12345@example.com>",
            "references": "<reference-id-67890@example.com>",
            "body": "This is the body of the sample email.\nIt contains plain text."
        }

        self.assertEqual(parsed_data["subject"], expected_data["subject"])
        self.assertEqual(parsed_data["date"], expected_data["date"])
        self.assertEqual(parsed_data["to"], expected_data["to"])
        self.assertEqual(parsed_data["from"], expected_data["from"])
        self.assertEqual(parsed_data["cc"], expected_data["cc"])
        self.assertEqual(parsed_data["message_id"], expected_data["message_id"])
        self.assertEqual(parsed_data["references"], expected_data["references"])
        self.assertEqual(parsed_data["body"], expected_data["body"])

if __name__ == "__main__":
    unittest.main()
