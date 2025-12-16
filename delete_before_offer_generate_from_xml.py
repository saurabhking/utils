import os
import commands
import xml.etree.ElementTree as ET

base_url = 'http://71.85.81.215:8300/assets/'
#os.system('curl -v -X POST -d @test.xml '+base_url)
import time
time.sleep(10)
offer_command=''
contentgroup_command=''
title_command=''
term_command=''
asset_command=''
preview_command=''

ET.register_namespace('offer',"http://www.cablelabs.com/namespaces/metadata/xsd/offer/1")
ET.register_namespace('placement',"http://www.cablelabs.com/namespaces/metadata/xsd/placementopportunity/1")
ET.register_namespace('vod30',"http://www.cablelabs.com/namespaces/metadata/xsd/vod30/1")
ET.register_namespace('title',"http://www.cablelabs.com/namespaces/metadata/xsd/title/1")
ET.register_namespace('',"http://www.cablelabs.com/namespaces/metadata/xsd/core/1")
ET.register_namespace('signaling',"http://www.cablelabs.com/namespaces/metadata/xsd/signaling/1")
ET.register_namespace('ad',"http://www.cablelabs.com/namespaces/metadata/xsd/ad/1")
ET.register_namespace('terms',"http://www.cablelabs.com/namespaces/metadata/xsd/terms/1")
ET.register_namespace('content',"http://www.cablelabs.com/namespaces/metadata/xsd/content/1")
ET.register_namespace('ericsson',"http://www.ericsson.com/namespaces/metadata/xsd/COD/1")
#ET.register_namespace('adid',"https://www.ad-id.org/api")
#ET.register_namespace('xsi',"http://www.w3.org/2001/XMLSchema-instance")

doc = ET.parse('test.xml')
root = doc.getroot()
for asset_tag in root.findall('{http://www.cablelabs.com/namespaces/metadata/xsd/core/1}Asset'):
	uri_atrib = asset_tag.get('uriId')
	if "Category" in uri_atrib:
		continue
	print uri_atrib
	curl=base_url+uri_atrib
	command = "curl -i --silent "+curl+" | grep ETag: | awk '{print $2}'"
	print(command)
	etag = commands.getstatusoutput(command)
	print(etag)
	etag = etag[1].strip('\r')
	asset_tag.attrib['eTag'] = etag
	print(asset_tag.attrib)
	if "Offer" in uri_atrib:
		offer_command = 'curl -i -X DELETE -H "If-Match: '+etag+'" '+base_url+uri_atrib
	if "ContentGroup" in uri_atrib:
		contentgroup_command = 'curl -i -X DELETE -H "If-Match: '+etag+'" '+base_url+uri_atrib
	if "Title" in uri_atrib:
		title_command = 'curl -i -X DELETE -H "If-Match: '+etag+'" '+base_url+uri_atrib
	if "Terms" in uri_atrib:
		term_command = 'curl -i -X DELETE -H "If-Match: '+etag+'" '+base_url+uri_atrib
	if "Asset" in uri_atrib:
		asset_command = 'curl -i -X DELETE -H "If-Match: '+etag+'" '+base_url+uri_atrib
	if "Preview" in uri_atrib:
		preview_command = 'curl -i -X DELETE -H "If-Match: '+etag+'" '+base_url+uri_atrib
	
doc.write('test.xml',encoding="us-ascii", xml_declaration=True, default_namespace=False, method="xml")

os.system(offer_command)
os.system(contentgroup_command)
os.system(title_command)
os.system(term_command)
os.system(asset_command)
os.system(preview_command)

#os.system('curl -v -X POST -d @test.xml '+base_url)

