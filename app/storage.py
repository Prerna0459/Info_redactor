import os
from google.cloud import storage

def gcs_client():
    return storage.Client(project=os.getenv("GCP_PROJECT_ID"))
def upload_bytes(bucket: str, blob_name: str, data: bytes, content_type: str = "application/octet-stream"):
    client = gcs_client()
    b = client.bucket(bucket)
    blob = b.blob(blob_name)
    blob.upload_from_string(data, content_type=content_type)
    return f"gs://{bucket}/{blob_name}"
