#!/usr/bin/python

import socket

ip = "172.16.61.169"
port = 7000
host = "rtsp://"+ip+":"+str(port)+" RTSP/1.0"
Require = "com.comcast.ngod.s6"
mac = "00000291a0b7"
OnDemandSessionId = "00000291a0b7000349fe"
Session = "6659806341063771828"
get_field = "erm_service_groups"




#req = "Request: SETUP "+host+"\r\nCSeq: 13\r\nOnDemandSessionId: "+OnDemandSessionId+"\r\nRequire: "+Require+"\r\nSessionGroup: MDMS\r\nSessionType: VOD\r\nTransport: MP2T/DVBC/UDP;unicast;service_group=3201;bandwidth=3125000;client="+mac+";\r\n\r\n"

#req = "Request: TEARDOWN "+host+"\r\nRequire: "+Require+"\r\nCSeq: 14\r\nSession: "+Session+"\r\nOnDemandSessionId: "+OnDemandSessionId+"\r\nReason: 200 'User stop'\r\n\r\n"

req = "Request: GET_PARAMETER "+host+"\r\nCSeq: 1\r\nContent-Length: 22\r\nContent-Type: text/parameters\r\nRequire: "+Require+"\r\n\n"+get_field+"\r\n\r\n"

#req = "Request: SETUP "+host+"\r\nCSeq: 1131\r\nMulticastTransport: MP2T/DVBC/UDP;multicast;bandwidth=3750000;multicast_address=239.21.255.18;multicast_port=5018;multicast_program=1;source_address=172.17.226.196;source_id=11300;destination=172.16.1.69\r\nOnDemandSessionId: 0001CE5C-11D7-0E5C-0050-448056994B11\r\nPolicy: priority=1\r\nRequire: "+Require+"\r\nSessionGroup: MDMS\r\nSessionType: SDV\r\nTransport: MP2T/DVBC/QAM;multicast;bandwidth=3750000;qam_destination=549000000.1;qam_name=LABZONE.12240;\r\n\r\n"

try:
	s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
	s.connect((ip, port))
	s.send(req)
	data = s.recv(1024)
	if len(data) == 0:
		exit(0)
	print(data)
except Exception as e:
	print(e)
