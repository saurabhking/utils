#This script reports session failure in prodution with more faileds details
import os
import csv
import pymongo 
from pymongo import MongoClient
from datetime import datetime, timedelta

yesterday = datetime.now() - timedelta(days=1)
datestring = yesterday.strftime('%m-%d-20%y')
print datestring

uri = "mongodb://admin:admin1234@98.8.123.4:27117/?authMechanism=SCRAM-SHA-1"
#uri = "mongodb://admin:admin1234@172.16.146.84:27117/?authMechanism=SCRAM-SHA-1"
connection = MongoClient(uri)
db = connection.SESSIONDB
collection_name = yesterday.strftime("session_documents_20%y_%m_%d")
collec = db.get_collection(collection_name)
print "Data Base details : ",collec

session_fail = open('prod_fsm-myaccount-failure-'+datestring+'.csv','wb')
wr_session_fail = csv.writer(session_fail)
header = []
header = ["Session_ID","Mac_Address","HeadEnd","Completion_Code","Error_Message"]
wr_session_fail.writerow(header)

sessQuery  =  collec.find({"completion_code":{ "$ne":"OK"},"component_data.NETWORK_ADAPTER.action":"GET_ACCOUNT","component_data.NETWORK_ADAPTER.service_type":"HTTP"},{"_id":0,    "sh_session_id":1,    "completion_code":1,    "error_message":1,   "component_data.NETWORK_ADAPTER.headend_name":1,    "component_data.NETWORK_ADAPTER.mac_address":1} )
for res in sessQuery:
	row = []
	session_id = res['sh_session_id']
	completion_code = res['completion_code']
	if('mac_address' not in res['component_data']['NETWORK_ADAPTER']):
		mac_address = "NULL"
	else:
		mac_address = res['component_data']['NETWORK_ADAPTER']['mac_address']
	headend_name = res['component_data']['NETWORK_ADAPTER']['headend_name']
	error_message = res['error_message']
	row.append(session_id)
	row.append(mac_address)
	row.append(headend_name)
	row.append(completion_code)
	row.append(error_message)
	wr_session_fail.writerow(row)
