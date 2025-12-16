import os
import sys
import pymongo 
import commands
from pymongo import MongoClient



mongo_uri = "mongodb://admin:admin1234@98.8.123.4:27017/?authMechanism=SCRAM-SHA-1"
connection = MongoClient(mongo_uri)
db = connection.MONACODB
collec = db.get_collection("assets")

def get_date(id):
  sessQuery  =  collec.find({"_type":"Offer", "status":"active","uri_id":id}, {"_id":0, "uri_id":1,"updated_at":1} )
  for res in sessQuery:
	  try:
		  print (res["uri_id"],unicode(res["updated_at"]))
	  except Exception as e:
		  print("error occur",str(e))

with open(sys.argv[1]) as f:
	lines = f.read().split("\n")
	for id in lines:
		#print('-------->',id)
		get_date(id)