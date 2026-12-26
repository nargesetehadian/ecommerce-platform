import boto3

class Bucket:
    """
    CDN bucket manager
    __init__ create connection.
    """
    def __init__(self):
        session= boto3.session.Session
        conn= session.client(
            SERVICE_NAME= "S3",
            AWS_ACCESS_KEY_ID= "f8e6a667-f90c-4bb8-ae78-0e22a68cbef3",
            AWS_SECRET_ACCESS_KEY= "72b1e7bd8de8d655fca2f9f6f3f659952b49d5ff7161c33807cbe5cd32c0ec08",
            ENDPOINT_URL= "https://s3.ir-central1.arvanstorage.ir",

        )

    def get_objects(self):
        result= self.conn.list_objects_v2(Bucket= "ecommerce-platform")
        if result["KeyCount"]:
            return result["Contents"]
        return None
    
bucket= Bucket()

