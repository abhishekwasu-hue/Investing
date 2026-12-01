"""S3-compatible storage test. Runs only when AMW_TEST_S3_ENDPOINT is set (CI container workflow starts MinIO); otherwise skipped (never silently 'passed')."""
import os
import pytest
from conftest import PDF, buy, create_published

pytestmark = pytest.mark.skipif(not os.environ.get("AMW_TEST_S3_ENDPOINT"), reason="AMW_TEST_S3_ENDPOINT not set (S3-compatible store not available; runs in the container CI workflow)")


def test_s3_roundtrip_and_presigned_download(client, ah, ch, category, monkeypatch):
    import boto3
    from app import storage
    from app.config import settings
    monkeypatch.setattr(settings, "s3_endpoint_url", os.environ["AMW_TEST_S3_ENDPOINT"])
    monkeypatch.setattr(settings, "s3_bucket", "amw-test")
    from botocore.config import Config
    c = boto3.client("s3", endpoint_url=settings.s3_endpoint_url, config=Config(request_checksum_calculation="when_required", response_checksum_validation="when_required"))
    try:
        c.create_bucket(Bucket="amw-test")
    except Exception:
        pass
    s3 = storage.S3Storage()
    key = s3.put(PDF)
    assert c.get_object(Bucket="amw-test", Key=key)["Body"].read() == PDF
    url = s3.presign(key, "x.pdf", 60)
    assert "X-Amz-Signature" in url or "Signature" in url
    s3.delete(key)
