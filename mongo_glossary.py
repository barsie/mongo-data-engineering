from pymongo import MongoClient

user = 'root'
password ='WJNTiIVEYJykEtluVECrze5X'
host = 'mongo'

# Create the connection url
connecturl = "mongodb://{}:{}@{}:27017/?authSource=admin".format(user,password,host)

# connect to mongo server
print("Connecting to mongo server")
connection = MongoClient(connecturl)

# Select a database
db = connection.training

# Select a collection
collection = db.mongo_glossary

# Create a sample document
doc1 = {"database":"a database contains collections"}
doc2 = {"collection":"a collection stores the documents"}
doc3 = {"document":"a document contains the data in the form or key value pairs."}

# Insert a sample document

print("Inserting a document into collection.")
db.collection.insert_one(doc1)
db.collection.insert_one(doc2)
db.collection.insert_one(doc3)

# query for all documents in 'training' database and 'python' collection

docs = db.collection.find()

print("Printing the documents in the collection.")

for document in docs:
    print(document)

# close the server connecton
print("Closing the connection.")
connection.close()
