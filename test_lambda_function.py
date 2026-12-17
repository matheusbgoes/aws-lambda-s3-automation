import json
import unittest

from lambda_function import extract_s3_objects, lambda_handler


class TestLambdaS3Automation(unittest.TestCase):
    def test_extract_s3_objects_decodes_key(self):
        event = {
            "Records": [
                {
                    "s3": {
                        "bucket": {"name": "meu-bucket-dados"},
                        "object": {"key": "relatorios%2Fvendas+2026.csv", "size": 2048},
                    }
                }
            ]
        }
        result = extract_s3_objects(event)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["bucket"], "meu-bucket-dados")
        self.assertEqual(result[0]["key"], "relatorios/vendas 2026.csv")
        self.assertEqual(result[0]["size"], "2048")

    def test_lambda_handler_returns_200_for_valid_event(self):
        event = {
            "Records": [
                {
                    "s3": {
                        "bucket": {"name": "ingest-bucket"},
                        "object": {"key": "entrada/arquivo.json", "size": 512},
                    }
                }
            ]
        }
        response = lambda_handler(event, None)
        self.assertEqual(response["statusCode"], 200)
        body = json.loads(response["body"])
        self.assertEqual(body["processed_count"], 1)
        self.assertEqual(body["objects"][0]["key"], "entrada/arquivo.json")

    def test_lambda_handler_returns_400_for_empty_records(self):
        response = lambda_handler({"Records": []}, None)
        self.assertEqual(response["statusCode"], 400)
        body = json.loads(response["body"])
        self.assertIn("error", body)

    def test_lambda_handler_returns_400_for_missing_s3_fields(self):
        response = lambda_handler({"Records": [{"s3": {"bucket": {}}}]}, None)
        self.assertEqual(response["statusCode"], 400)


if __name__ == "__main__":
    unittest.main()
