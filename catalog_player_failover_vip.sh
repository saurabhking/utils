#!/bin/bash -x
echo "Script Started at `date`"
Primary="172.17.226.199"
VIP=172.17.226.196
qamport=5018
VIPInterface="eth0:0"

secondary()
{
IP1=`grep IPADDR /etc/sysconfig/network-scripts/ifcfg-eth0 | cut -d= -f2`
IP2=`grep IPADDR /etc/sysconfig/network-scripts/ifcfg-$VIPInterface | cut -d= -f2`
timeout 1 /usr/sbin/tcpdump -s 0 -c 5 -i eth0 port $qamport and  src $IP1 > count1.txt
timeout 1 /usr/sbin/tcpdump -s 0 -c 5 -i $VIPInterface port $qamport and  src $IP2 > count2.txt
checkMulticast=`wc -l count1.txt | awk '{print $1}'`
checkMulticast2=`wc -l count2.txt | awk '{print $1}'`

#Check if VIP is released in other VM
ping -c 1 $IP2
rc=$?

if [ $checkMulticast -eq 5 ] && [ $rc -ne 0 ]
then
#Stop multicast
echo "Stopping Service at `date`"
#/sbin/service catalog_player_service stop
/sbin/service UdpStreamer stop

#Enable VIP Interface
/sbin/ifup $VIPInterface
sleep 2

#Start multicast
#/sbin/service catalog_player_service start
/sbin/service UdpStreamer start
echo "Started Service at `date`"
elif [ $checkMulticast2 -ne 5 ] && [ "$(/sbin/ifconfig $VIPInterface | grep  "inet addr" | awk '{print $2}' | cut -d ":" -f2)" == $VIP ] && [ "$(curl http://$Primary:8080/catalog_player_service/api/status)" == OK ]
then
/sbin/ifdown $VIPInterface
fi
echo "Script Ended at `date`"
}

primary()
{
IP1=`grep IPADDR /etc/sysconfig/network-scripts/ifcfg-eth0 | cut -d= -f2`
IP2=`grep IPADDR /etc/sysconfig/network-scripts/ifcfg-$VIPInterface | cut -d= -f2`
timeout 1 /usr/sbin/tcpdump -s 0 -c 5 -i eth0 port $qamport and  src $IP1 > count1.txt
timeout 1 /usr/sbin/tcpdump -s 0 -c 5 -i $VIPInterface port $qamport and  src $IP2 > count2.txt
checkMulticast=`wc -l count1.txt | awk '{print $1}'`
checkMulticast2=`wc -l count2.txt | awk '{print $1}'`

#Check if VIP is released in other VM
ping -c 1 $IP2
rc=$?

if [ $checkMulticast -eq 5 ] && [ $rc -ne 0 ]
then
#Stop multicast
echo "Stopping Service at `date`"
#/sbin/service catalog_player_service stop
/sbin/service UdpStreamer stop

#Enable VIP Interface
/sbin/ifup $VIPInterface
sleep 2

#Start multicast
#/sbin/service catalog_player_service start
/sbin/service UdpStreamer start
echo "Started Service at `date`"
elif [ $checkMulticast2 -ne 5 ] && [ "$(/sbin/ifconfig $VIPInterface | grep  "inet addr" | awk '{print $2}' | cut -d ":" -f2)" == $VIP ] && [ "$(curl http://$Primary:8080/catalog_player_service/api/status)" != OK ]
then
/sbin/ifdown $VIPInterface
fi
echo "Script Ended at `date`"
}

check_primary()
{
PrimaryStatus=$(curl http://$Primary:8080/catalog_player_service/api/status)
if [ "$PrimaryStatus" != OK ] && [ "$(/sbin/ifconfig $VIPInterface | grep  "inet addr" | awk '{print $2}' | cut -d ":" -f2)" != $VIP ]; then
echo "Primary is Down, Starting VIP in Secondary"
/sbin/ifup $VIPInterface
fi
}

case "$1" in
  primary)
        primary
        ;;
  secondary)
        secondary
        ;;
  check_primary)
        check_primary
        ;;
  *)
        echo $"Usage: $0 {primary|secondary|check_primary}"
        exit 3
esac
