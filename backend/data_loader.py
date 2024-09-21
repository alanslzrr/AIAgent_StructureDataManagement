import os
import pymongo

def setup_mongodb():
    uri = os.environ["MONGODB_URI"]
    client = pymongo.MongoClient(uri)
    db = client["calibration_database"]
    collection = db["calibration_data"]
    print(f"MongoDB connection established. Collection: {collection.name}")
    return collection