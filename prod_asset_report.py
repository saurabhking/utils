#This script reports session failure in prodution with more faileds details
import os
import csv
import pymongo 
from pymongo import MongoClient
from datetime import datetime, timedelta

datestring = datetime.now().strftime('%m-%d-20%y')

#uri = "mongodb://admin:admin1234@172.28.55.100:27017/?authMechanism=SCRAM-SHA-1"
uri = "mongodb://admin:admin1234@172.16.146.84:27017/?authMechanism=SCRAM-SHA-1"
connection = MongoClient(uri)
db = connection.MONACODB
collec = db.get_collection("assets")
print "Data Base details : ",collec

session_fail = open('producation_assets-'+datestring+'.csv','wb')
wr_session_fail = csv.writer(session_fail)
header = []
header = ["Title","Title_Id","Package_Id","Privider","Product","Start_Date","End_Date"]
wr_session_fail.writerow(header)

sessQuery  =  collec.find({"_type":"Offer","product":{"$ne":"ADS"},"start_date_time":{"$lte" : datetime.now()},"end_date_time":{"$gte" : datetime.now()},"status":"active"},{"cached_title_brief":1,"cached_promo_content_group.title.uri_id":1,"uri_id":1,"provider":1,"product":1,"start_date_time":1,"end_date_time":1,"_id":0} )
for res in sessQuery:
	row = []
	cached_title_brief = res['cached_title_brief']
	title_uri = res['cached_promo_content_group']['title']['uri_id']
	offer_uri = res['uri_id']
	provider = res['provider']
	product = res['product']
	start_date_time = res['start_date_time']
	end_date_time = res['end_date_time']
	row.append(cached_title_brief.encode('utf8'))
	row.append(title_uri)
	row.append(offer_uri)
	row.append(provider)
	row.append(product)
	row.append(start_date_time)
	row.append(end_date_time)
	wr_session_fail.writerow(row)