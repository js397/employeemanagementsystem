from motor.motor_asyncio import AsyncIOMotorClient

#connect to mongodb
mongo = "mongodb://localhost:27017"
#create a new client and connect to the server
client = AsyncIOMotorClient(mongo)
#choose a database
db = client["Employee"]
#choose the collection (table in SQL)
collection = db["employees"]
