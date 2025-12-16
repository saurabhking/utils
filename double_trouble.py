import sys
import pymongo
from pymongo import MongoClient
from datetime import datetime

uri = "" 

if(len(sys.argv) > 1):
	if (sys.argv[1] == "prod"): 
		uri = "mongodb://admin:admin1234@172.28.55.100:27017/?authMechanism=SCRAM-SHA-1"
	elif (sys.argv[1] == "pprd"): 
		uri = "mongodb://admin:admin1234@172.16.144.92:27017/?authMechanism=SCRAM-SHA-1"
	elif(sys.argv[1] == "int"):
		uri = "mongodb://admin:admin1234@172.16.146.84:27017/?authMechanism=SCRAM-SHA-1"
	elif(sys.argv[1] == "test"):
		uri = "mongodb://admin:admin1234@172.16.145.84:27017/?authMechanism=SCRAM-SHA-1"
	else:
		exit()
else:
	exit()

c = MongoClient(uri)
db = c.MONACODB;

print datetime.now() 

int32 = db.assets.find({"_type":"Offer","offering_ids": { "$type" : 16 } })
double = db.assets.find({"_type":"Offer","offering_ids": { "$type" : 1 } })
print(sys.argv[1], "asset collection offering DOUBLE:",double.count(),"INT32:",int32.count())

int32 = db.offerings.find({"offering_id": { "$type" : 16 } })
double = db.offerings.find({"offering_id": { "$type" : 1 } })
print(sys.argv[1], "offerings collection offering DOUBLE:",double.count(),"INT32:",int32.count())

