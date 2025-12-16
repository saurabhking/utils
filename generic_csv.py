#This script reports session failure in prodution with more faileds details
import os
import csv
import pymongo 
import json
from pymongo import MongoClient
from datetime import datetime, timedelta



def rec_vals(object):
	try:
		json.loads(object)
	except:
		return object
	value = object.values()	
	rec_vals(value)	

yesterday = datetime.now() - timedelta(days=1)
datestring = yesterday.strftime('%m-%d-20%y')
#print datestring

#uri = "mongodb://admin:admin1234@172.28.55.100:27117/?authMechanism=SCRAM-SHA-1"
uri = "mongodb://admin:admin1234@172.16.146.84:27117/?authMechanism=SCRAM-SHA-1"
connection = MongoClient(uri)
db = connection.SESSIONDB
collection_name = yesterday.strftime("session_documents_20%y_%m_%d")
collec = db.get_collection(collection_name)
print "Data Base details : ",collec

#session_fail = open('prod_fsm-session-failure-'+datestring+'.csv','wb')
#wr_session_fail = csv.writer(session_fail)
header = []
header = ["Session_ID","Completion_Code","Client","Asset","HeadEnd","Error_Message"]
#wr_session_fail.writerow(header)

sessQuery  =  collec.find({"completion_code":{ "$ne":"OK"},"component_data.NETWORK_ADAPTER.service_type":"DSMCC"},{"_id":0,    "sh_session_id":1,    "completion_code":1,    "component_data.NETWORK_ADAPTER.client_type":1,    "component_data.NETWORK_ADAPTER.delivery_id":1,    "component_data.NETWORK_ADAPTER.offering_id":1,   "component_data.NETWORK_ADAPTER.headend_name":1,    "error_message":1} )
for res in sessQuery:
	row = []
	values = res.values()
	for object in values:
		print(object)
		value = rec_vals(object)
		print(value)
	break
  #wr_session_fail.writerow(row)