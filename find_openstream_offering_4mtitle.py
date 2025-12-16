#This script reports session failure in prodution with more faileds details
import os
import csv
import pymongo 
from pymongo import MongoClient


uri = "mongodb://admin:admin1234@172.28.55.100:27017/?authMechanism=SCRAM-SHA-1"
connection = MongoClient(uri)
db = connection.ADAPTERDB
collec = db.get_collection("openstream_offerings")
print "Data Base details : ",collec
offerQuery = ""
with open("file") as f:
	lines = f.read().splitlines()
	for line in lines:
		offerQuery  =  collec.find({"headendId": "stevens_pt","titleAsset.metadata": {"$elemMatch": {"name": "AMS::Asset_ID","value": line}}},{"_id":0,"price":1,"packageAsset.assetName":1,"rentalDuration":1,"movieAsset.title":1})
		for asset in offerQuery:
			row = []
			price = asset['price']
			assetname = asset['packageAsset']['assetName']
			title = asset['movieAsset']['title']
			rentalDuration = asset['rentalDuration']
			if(price > 0):
				print(line,title,assetname,rentalDuration,price)