import boto3

class Bucket:
    """
    CDN bucket manager
    __init__ create connection.
    """
    def __init__(self):
        session= boto3.session.Session()
        self.conn= session.client(
            service_name= "s3",
            aws_access_key_id= "f8e6a667-f90c-4bb8-ae78-0e22a68cbef3",
            aws_secret_access_key= "72b1e7bd8de8d655fca2f9f6f3f659952b49d5ff7161c33807cbe5cd32c0ec08",
            endpoint_url= "https://s3.ir-central1.arvanstorage.ir",

        )

    def get_objects(self):
        result= self.conn.list_objects_v2(Bucket= "ecommerce-platform")
        if result["KeyCount"]:
            return result["Contents"]
        return None


def delete_objects(self , key):
    self.conn.delete_objects(bucket= "ecommerce-platform" , Key=key)
    return True


bucket= Bucket()

