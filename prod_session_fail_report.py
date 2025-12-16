#This script reports session failure in prodution with more faileds details
import os
import csv
import pymongo 
from pymongo import MongoClient
from datetime import datetime, timedelta

yesterday = datetime.now() - timedelta(days=0)
datestring = yesterday.strftime('%m-%d-20%y')
print datestring

uri = "mongodb://admin:admin1234@98.8.123.4:27117/?authMechanism=SCRAM-SHA-1"
#uri = "mongodb://admin:admin1234@172.16.146.84:27117/?authMechanism=SCRAM-SHA-1"
connection = MongoClient(uri)
db = connection.SESSIONDB
collection_name = yesterday.strftime("session_documents_20%y_%m_%d")
collec = db.get_collection(collection_name)
print "Data Base details : ",collec

session_fail = open('prod_fsm-session-failure-'+datestring+'.csv','wb')
wr_session_fail = csv.writer(session_fail)
header = []
header = ["Session_ID","Completion_Code","Client","Asset","Action","HeadEnd","Time","Error_Message"]
wr_session_fail.writerow(header)

sessQuery  =  collec.find({"completion_code":{ "$ne":"OK"},"component_data.NETWORK_ADAPTER.service_type":"DSMCC"},{"_id":0,    "sh_session_id":1,    "completion_code":1,    "component_data.NETWORK_ADAPTER.client_type":1,    "component_data.NETWORK_ADAPTER.delivery_id":1,    "component_data.NETWORK_ADAPTER.offering_id":1, "component_data.NETWORK_ADAPTER.action":1,  "component_data.NETWORK_ADAPTER.headend_name":1,  "statistics.end_time_iso":1  ,"error_message":1} )
for res in sessQuery:
	row = []
	session_id = res['sh_session_id']
	completion_code = res['completion_code']
	client_type = res['component_data']['NETWORK_ADAPTER']['client_type']
	if(client_type == "AVN"):
		asset_id = res['component_data']['NETWORK_ADAPTER']['delivery_id']
	else:
		asset_id = res['component_data']['NETWORK_ADAPTER']['offering_id']
	action = res['component_data']['NETWORK_ADAPTER']['action'] 
	headend_name = res['component_data']['NETWORK_ADAPTER']['headend_name']
	time = res['statistics']['end_time_iso']
	if('error_message' in res):
	  error_message = res['error_message']
	else:
	  error_message = "error_message was not present"
	row.append(session_id)
	row.append(completion_code)
	row.append(client_type)
	row.append(asset_id)
	row.append(action)
	row.append(headend_name)
	row.append(time)
	row.append(error_message)
	wr_session_fail.writerow(row)
