import pymongo
uri = "mongodb+srv://root:root@cluster0.r2qxqny.mongodb.net/?retryWrites=true&w=majority"
client = pymongo.MongoClient(uri)
db = client['Finalproject']
collections = db.list_collection_names()

for collection in collections:
    print(collection)

documents = db['vets'].find()
for document in documents:
    print(document)

