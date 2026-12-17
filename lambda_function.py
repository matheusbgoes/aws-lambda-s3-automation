import json
import logging
import urllib.parse
from typing import Any, Dict, List

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def extract_s3_objects(event: Dict[str, Any]) -> List[Dict[str, str]]:
    """Extrai bucket, chave decodificada e tamanho dos registros S3 do evento."""
    records = event.get("Records")
    if not isinstance(records, list) or not records:
        raise ValueError("Evento S3 inválido: campo 'Records' ausente ou vazio.")

    objects: List[Dict[str, str]] = []
    for record in records:
        s3_info = record.get("s3")
        if not isinstance(s3_info, dict):
            raise ValueError("Registro inválido: bloco 's3' ausente.")

        bucket_name = s3_info.get("bucket", {}).get("name")
        raw_key = s3_info.get("object", {}).get("key")
        if not bucket_name or not raw_key:
            raise ValueError("Registro S3 incompleto: 'bucket.name' ou 'object.key' ausente.")

        decoded_key = urllib.parse.unquote_plus(raw_key, encoding="utf-8")
        size = s3_info.get("object", {}).get("size", 0)
        objects.append(
            {
                "bucket": bucket_name,
                "key": decoded_key,
                "size": str(size),
            }
        )
    return objects


def lambda_handler(event: Dict[str, Any], context: Any) -> Dict[str, Any]:
    """Handler AWS Lambda acionado por eventos de criação de objeto no Amazon S3."""
    try:
        processed = extract_s3_objects(event)
        for item in processed:
            logger.info(
                json.dumps(
                    {
                        "event": "s3_object_processed",
                        "bucket": item["bucket"],
                        "key": item["key"],
                        "size_bytes": item["size"],
                    },
                    ensure_ascii=False,
                )
            )
        return {
            "statusCode": 200,
            "body": json.dumps(
                {
                    "message": "Automação executada com sucesso.",
                    "processed_count": len(processed),
                    "objects": processed,
                },
                ensure_ascii=False,
            ),
        }
    except ValueError as exc:
        logger.warning(json.dumps({"event": "invalid_s3_event", "error": str(exc)}, ensure_ascii=False))
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(exc)}, ensure_ascii=False),
        }
