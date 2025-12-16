import requests

def mdms_curl():
  with open('file.txt') as f:
    ids = f.readlines()
    for id in ids:
      #Producation
      #mdms_url = 'http://mdms-cat.charter.com:8400/service/catalog/equipment/000002318a6c/offers?id='+id.strip()
      #integration
      #mdms_url = 'http://71.85.81.216:8400/service/catalog/equipment/000004faed61/offers?id='+id.strip()
      #preprod
      mdms_url = 'http://172.30.121.84:8400/service/catalog/equipment/0000029384ef/offers?id='+id.strip()
      #print(mdms_url)
      r = requests.get(mdms_url)
      #print(r.text)
      #print(r.status_code)
      if(r.status_code != 200):
        print(id) 
  
  
       
mdms_curl()
