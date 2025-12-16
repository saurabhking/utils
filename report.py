
#Script to get the MDMS reports from the session documents

# Import the required libs
import sys
import csv
import json 
from bson.json_util import dumps
import pymongo
from pymongo import MongoClient
from datetime import datetime, timedelta

yesterday = datetime.now() - timedelta(days=2)
datestring = yesterday.strftime('%m-%d-20%y')
print datestring

uri = "" 
# Search the data
# Preprod db 172.16.144.92
# Prod db 172.28.55.100 

if(len(sys.argv) > 1):
	if (sys.argv[1] == "prod"): 
		uri = "mongodb://admin:admin1234@172.28.55.100:27117/?authMechanism=SCRAM-SHA-1"
	elif (sys.argv[1] == "preprod"): 
		uri = "mongodb://admin:admin1234@172.16.144.92:27117/?authMechanism=SCRAM-SHA-1"
	elif(sys.argv[1] == "integration"):
		uri = "mongodb://admin:admin1234@172.16.146.84:27117/?authMechanism=SCRAM-SHA-1"
	elif(sys.argv[1] == "test"):
		uri = "mongodb://admin:admin1234@172.16.145.84:27117/?authMechanism=SCRAM-SHA-1"
	else:
		exit()
else:
	exit()

myfile = open(sys.argv[1] + "_mdms_summary_report_" + datestring + ".csv", 'wb')

wr = csv.writer(myfile)
header = ["MDMS Report HE Based Action Error Counts"]
wr.writerow([datestring])
wr.writerow(header)

c = MongoClient(uri)
db = c.SESSIONDB;

collection_name = yesterday.strftime("session_documents_20%y_%m_%d")
#collection_name = "session_documents_2017_08_09"
print str(collection_name)
collec = db.get_collection(collection_name)

print "Running Error Query" 
print datetime.now() 

cursor_err = collec.aggregate([{"$match" : {"completion_code":{ "$ne":"OK"}}},{"$group" : { "_id" :{"action":"$component_data.NETWORK_ADAPTER.action","headend":"$component_data.NETWORK_ADAPTER.headend_name","fail_reason":"$completion_code"},"totalcount": { "$sum": 1}}},{"$group" : {"_id" :"$_id.headend", "headenderror": { "$sum": "$totalcount" },"actions":{"$push": {"action":"$_id.action","error":"$_id.fail_reason","count": "$totalcount"}}}}])

print datetime.now()
print "Error Query Done" 

listhe = []
with open(yesterday.strftime("%m-%d-20%y_error.json"), 'w') as outfile:
  outfile.write(dumps(cursor_err))
for row in cursor_err:
	print row
	he = row['_id']
	lhe = []
	if(he != None):
		lhe.append(he)
		
	else:
		lhe.append("HE NOT REPORTED")
	listhe.append(lhe)
	i = 0 
	lsize = len(row['actions'])
	lactions = []	
	while ( i < lsize):
		action = row['actions'][i]['action']
		d = {}
                d = (row['actions'][i]['error'],row['actions'][i]['count'])	
		if not lactions:
				lactions.append(action)
				lhe.append(lactions)
				
				lactions.append(d)
		else: 
				flag = 0
				for elem in lhe:
					if elem[0] == action:
						print "Action found " + str(elem)  
						lactions = elem
						lactions.append(d)
						flag = 1
				if flag == 0:
					#print action  
					lactions = []
					lactions.append(action)
					lhe.append(lactions)
					lactions.append(d)
		i = i  + 1
	#break

for elem in listhe:
	print elem 
	print "----------------------" 
print "Run Success Query" 
print datetime.now() 

cursor = collec.aggregate([{"$match" : {"completion_code":{ "$eq":"OK"},"component_data.NETWORK_ADAPTER.action":{ "$ne":"HEARTBEAT"}}},{"$group" : {"_id" :{"action":"$component_data.NETWORK_ADAPTER.action","headend":"$component_data.NETWORK_ADAPTER.headend_name"},"totalcount": { "$sum": 1 }}},{"$group" : {"_id" :"$_id.headend","actions":{"$push": { "action":"$_id.action","count": "$totalcount"}}}}])

print datetime.now() 
print "Success Query Done"

with open(yesterday.strftime("%m-%d-20%y_success.json"), 'w') as outfile:
  outfile.write(dumps(cursor))
for elem in listhe:
        print elem
        print "----------------------"


for row in cursor:
        #print row
	he = row['_id']
	if(he == None):
		he = "HE NOT REPORTED"
	heIndex = 0 
	listLen = len(listhe)
	#print "Lenght of listhe is " + str(len(listhe))
	# Find the HE Index for row to insert success counter for actions  
	while(heIndex < listLen):
		if(listhe[heIndex][0] == he):
			break
		else:
			heIndex = heIndex + 1
	lhe = []
	if(heIndex == listLen):	
		lhe.append(he)
		listhe.append(lhe)
	j = 0 
	lsize = len(row['actions'])
	#print "lsize is " +str(lsize)
        while (j < lsize):
		action = row['actions'][j]['action']
		#print action 
		d = {}
                d = ("Total Success Count",row['actions'][j]['count'])

	 	actionId = 1
		#print "Len of listhe(heindex is " + str(len(listhe[heIndex]))
		#print "heIndex = " + str(heIndex) + " actiodId  = " + str(actionId)
		while(actionId < len(listhe[heIndex])):
			#print listhe[heIndex][actionId][0]
			if(action == listhe[heIndex][actionId][0]):
				#print "I came" 
				break
			else:
				actionId = actionId + 1
			
			#print "Actionid found is " + str(actionId)
		
		if(actionId == len(listhe[heIndex])):
			#listhe[heIndex].append(action) 
			laction = []
			laction.append(action)
	                laction.append(d)
			listhe[heIndex].append(laction) 
		else:
			listhe[heIndex][actionId].append(d)
			
		j = j + 1
for elem in listhe:
	list = []
	list.append(elem[0])
	wr.writerow(list)
	i = 1  
	while(i < len(elem)):
		listh = []
		listv = []
		listh.append(elem[i][0])
		listh.append(" ")
		listv.append(" ")
		listv.append(" ")
		j = 1 
		while( j < len(elem[i])):
			d = elem[i][j]
			listh.append(d[0])
			listv.append(d[1])
			j = j + 1
		i = i + 1
		wr.writerow(listh)
		wr.writerow(listv)
''' 
[u'ctec_a7h2', [u'SETUP', (u'ASSET_NO_PLAYABLE_ASSETS_FOUND', 1), (u'STREAM_PUMP_ERROR', 5), ('Total Success Count', 24)], [u'TEARDOWN', ('Total Success Count', 30)], [u'AVN_SET_BOOKMARK', ('Total Success Count', 8)], [u'AVN_GET_RENTAL', ('Total Success Count', 8)], [u'GET_ACCOUNT', ('Total Success Count', 9)]]
'''


