from pymongo import MongoClient

Mongo_URL = "mongodb://localhost:27017"
client = MongoClient(Mongo_URL)
db = client["myDatabase"]
users_collection = db["Users"]

