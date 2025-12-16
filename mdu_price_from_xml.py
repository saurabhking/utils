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
eTag = ''
doc = ET.parse('test.xml')
root = doc.getroot()
for asset_tag in root.findall('{http://www.cablelabs.com/namespaces/metadata/xsd/core/1}Asset'):
	uri_atrib = asset_tag.get('uriId')
	if "Terms" in uri_atrib:
		print uri_atrib
		base_url=base_url+uri_atrib

os.system('curl '+base_url+' > term_asset.xml')
doc = ET.parse('term_asset.xml')
root = doc.getroot()
for asset_tag in root.findall('{http://www.cablelabs.com/namespaces/metadata/xsd/core/1}Asset'):
	eTag = asset_tag.get('eTag')
	print(eTag)
for price in root.iter('{http://www.cablelabs.com/namespaces/metadata/xsd/terms/1}SuggestedPrice'):
	new_price = float(price.text) + 1
	print(new_price)
	price.text = str(new_price)
for market_tag in root.iter('{http://www.ericsson.com/namespaces/metadata/xsd/COD/1}Market'):
	price_val = market_tag.get('price')
	new_price_val = float(price_val) + 1
	print(new_price_val)
	market_tag.set('price',str(new_price_val))
doc.write('term_asset.xml')

os.system('curl -v -X PUT -H "If-Match:'+eTag+'" -d @term_asset.xml '+base_url)



