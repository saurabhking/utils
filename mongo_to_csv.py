import json
import pymongo
from pymongo import MongoClient
import datetime


def printValues(obj,tmp):
  for key in obj:
    if isinstance(obj[key], dict):
      printValues(obj[key],tmp);   
    else:
      tmp.append(str(obj[key]).encode("utf-8"))
  print(tmp)

#uri = "mongodb://admin:admin1234@98.8.123.4:27117/?authMechanism=SCRAM-SHA-1"
uri = "mongodb://admin:admin1234@98.8.123.4:27017/?authMechanism=SCRAM-SHA-1"
#uri = "mongodb://admin:admin1234@172.16.146.84:27017/?authMechanism=SCRAM-SHA-1"
connection = MongoClient(uri)
db = connection.MONACODB
#db = connection.SESSIONDB
#collec = db.get_collection("session_documents_2018_11_02")
#collec = db.get_collection("application_logs")
collec = db.get_collection("assets")
#print "Data Base details : ",collec
start = datetime.datetime(2018, 11, 5, 0, 0, 0, 000)
end = datetime.datetime(2018, 10, 13, 23, 59, 0, 000)
search = '^((?!MovieType).)*$'

#----------------------duplicate asset ingest count after perticuler date
#sessQuery  =  collec.aggregate([{"$match" : {"operation":"POST","response_code":200,"created_at":{"$gt" : start},"logging_type":"ingest"}},{"$group" : {"_id" :"$logging_items.uri_id","count": { "$sum": 1 }}}])
#----------------------active assets get start_date and end_date
#sessQuery  =  collec.find({"_type":"Offer", "status":"active"}, {"_id":0, "uri_id":1, "master_term_uri_id":1, "updated_at":1, "cached_promo_content_group.start_date_time":1, "cached_promo_content_group.end_date_time":1} )
#----------------------active assets get offer_id and movie id
sessQuery  =  collec.find({"_type":"Offer", "status":"active"}, {"_id":0, "uri_id":1, "cached_content_groups.movies.uri_id":1} )
#----------------------assets ingest in mdms in particular date/time
#sessQuery  =  collec.find({"operation":"POST","response_code":200,"created_at":{"$gt" : start,"$lt":end},"logging_type":"ingest"},{"_id":0,"logging_items.uri_id":1})
#----------------------SEVODINT-1188 incorrect BITRATE
#sessQuery  =  collec.find({"status" : "active","_type" : "Movie","is_hd_content":False, "bit_rate" : {"$gt":3100 ,"$lt":3125000}},{"_id":0,"uri_id":1,"bit_rate":1})
#----------------------SEVODINT-1188 incorrect BITRATE session fail
#sessQuery  =  collec.find({"component_data.NETWORK_ADAPTER.action":"TEARDOWN","component_data.NETWORK_ADAPTER.service_type":"DSMCC","component_data.NETWORK_ADAPTER.client_teardown_reason.description":"Client rejected assigned resource"},{"_id":0,"sh_session_id":1,"component_data.ASSET.offer_uri":1,"component_data.ASSET.title_long":1,"component_data.ASSET.assets.bandwidth":1,"component_data.NETWORK_ADAPTER.client_type":1})
#----------------------regex windcard search
#sessQuery  =  collec.find({"ingest_body":{ "$regex": search}},{"_id":1})
#----------------------SEVODINT-1231 Without Movie Asset
#sessQuery  =  collec.find({"_type":"Offer","status":"active", "cached_content_groups.movies": {"$eq" : None}},{"uri_id":1,"_id":0})
#sessQuery  =  collec.aggregate([{"$match" : {"status": "active","_type": "Title"}},{"$group" : {"_id" :{"action":"$asset_name"},"count": { "$sum": 1 }}}])
#----------------------Asset Failing in Pump due to timeout
#sessQuery  =  collec.find({"component_data.NETWORK_ADAPTER.action":"SETUP","component_data.NETWORK_ADAPTER.service_type": "DSMCC"},{"component_data.ASSET.offer_uri":1,"component_data.ASSET.title_brief":1,"_id":0,"completion_code":1}#----------------------producation proxy failure due to timeout
#sessQuery  =  collec.find({"component_data.NETWORK_ADAPTER.action": "SETUP","completion_code": "MISSING_REQUIRED_FIELD","component_data.NETWORK_ADAPTER.service_type": "DSMCC_PROXY"},{"_id":0,"sh_session_id":1,"statistics.response_time_ms":1,"component_data.NETWORK_ADAPTER.headend_name":1})
#----------------------offering queue excution time
#sessQuery  =  collec.find({"state" : "complete"},{"total_processing_time_millis":1,"created_at" :1,"_id" :0})
#sessQuery  =  collec.find({"created_at" : { "$gt" : start}, "state":"complete"}, {"_id":0, "offer_uri_id":1, "created_at":1, "end_processing_time":1, "total_processing_time_millis":1})
#sessQuery  =  collec.aggregate([{"$group" : {"_id" :{"asset":"$titleAssetID"},"count": { "$sum": 1 }}}])
#-----For MARK AD_CONTENT_ID-----------
#sessQuery  =  collec.find({"component_data.NETWORK_ADAPTER.action": "SETUP" ,"component_data.NETWORK_ADAPTER.service_type": "DSMCC","component_data.ASSET.title_ad_content_id":{"$exists":True}},{"_id":0,"sh_session_id":1,"component_data.ASSET.provider_id":1,"component_data.ASSET.title_ad_content_id":1})

for res in sessQuery:
	try:
		#print (res)
		movie_id = "NULL"   
		if(res['cached_content_groups']['movies']):
			movie_id = res['cached_content_groups']['movies']['uri_id']
		print (res['uri_id'],movie_id)
		#print (res['sh_session_id'],res['component_data']['ASSET']['provider_id'],res['component_data']['ASSET']['title_ad_content_id'])
		#print (res['offer_uri_id'],unicode(res['created_at']),unicode(res['end_processing_time']),res['total_processing_time_millis'])
		#print (res['uri_id'],res['master_term_uri_id'],unicode(res['updated_at']),unicode(res['cached_promo_content_group']['start_date_time']),unicode(res['cached_promo_content_group']['end_date_time']))
		#print(res["completion_code"],res["component_data"]["ASSET"]["title_brief"],res["component_data"]["ASSET"]["offer_uri"],len(res["component_data"]["ADMNG_SETUP"]["segments"]))
		#print(res["sh_session_id"],res["component_data"]["NETWORK_ADAPTER"]["client_type"],res["component_data"]["ASSET"]["offer_uri"],res["component_data"]["ASSET"]["assets"][0]["bandwidth"])
		#print(res["sh_session_id"],res["component_data"]["NETWORK_ADAPTER"]["headend_name"],res["statistics"]["response_time_ms"])
		tmp = []
		#printValues(res,tmp)
	except Exception as e:
		print("error occur",str(e))
   

