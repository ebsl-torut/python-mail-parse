import unittest
import os
from src.eml_parser.parser import parse_eml

class TestEmlParser(unittest.TestCase):

    def test_parse_eml_utf8(self):
        """UTF-8エンコードされたEMLファイルのパースをテストする"""
        eml_path = os.path.join("data", "sample.eml")
        parsed_data = parse_eml(eml_path)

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

    def test_parse_eml_iso2022jp(self):
        """ISO-2022-JPエンコードされたEMLファイルのパースをテストする"""
        eml_path = os.path.join("data", "sample_jp.eml")
        parsed_data = parse_eml(eml_path)

        expected_data = {
            "subject": "日本語の件名",
            "date": "Wed, 20 Aug 2025 11:00:00 +0900",
            "to": "receiver-jp@example.com",
            "from": "sender-jp@example.com",
            "cc": None, # sample_jp.eml には Cc がない
            "message_id": "<sample-jp-message-id-67890@example.com>",
            "references": None, # sample_jp.eml には References がない
            "body": "これはiso-2022-jpでエンコードされたメールの本文です。"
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
