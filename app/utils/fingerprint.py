import hashlib
import json


def generate_fingerprint(payload: dict) -> str:
    """
    Generate stable fingerprint for event deduplication.
    """

    normalized_payload = json.dumps(
        payload,
        sort_keys=True
    )

    return hashlib.md5(
        normalized_payload.encode()
    ).hexdigest()