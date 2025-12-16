import os
import commands
import xml.etree.ElementTree as ET

#base_url = 'http://71.85.81.215:8300/assets/'
base_url = 'http://172.30.83.16:8300/assets/'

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
	asset_tag.attrib['eTag'] = etag[1].strip('\r')
	print(asset_tag.attrib)
doc.write('test.xml',encoding="us-ascii", xml_declaration=True, default_namespace=False, method="xml")

os.system('curl -v -X POST -d @test.xml '+base_url)




