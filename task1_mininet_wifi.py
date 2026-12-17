#!/usr/bin/env python3
"""
Task 1: Mininet-WiFi two-AP mobility demonstration.
Replace STUDENT_ID and ASSIGNED_UDP_PORT before running.
Run with the Mininet-WiFi Python environment and suitable privileges.
"""
from mininet.node import Controller
from mininet.link import TCLink
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.cli import CLI
from mn_wifi.node import OVSKernelAP

STUDENT_ID = "REPLACE_WITH_STUDENT_ID"
UDP_PORT = "REPLACE_WITH_ASSIGNED_UDP_PORT"

def topology():
    net = Mininet_wifi(controller=Controller, link=TCLink,
                       accessPoint=OVSKernelAP)
    info("*** Creating controller and wireless nodes\n")
    net.addController("c0")
    ap1 = net.addAccessPoint(
        "ap1", ssid="UH-AP1", mode="g", channel="1",
        position="20,50,0", range=35, failMode="standalone",
        encrypt="wpa2", passwd=STUDENT_ID
    )
    ap2 = net.addAccessPoint(
        "ap2", ssid="UH-AP2", mode="g", channel="6",
        position="120,50,0", range=35, failMode="standalone",
        encrypt="wpa2", passwd=STUDENT_ID
    )
    sta1 = net.addStation(
        "sta1", ip="10.0.0.1/24", mac="00:00:00:00:00:01",
        position="25,50,0", encrypt="wpa2", passwd=STUDENT_ID
    )
    udp = net.addStation(
        "udp", ip="10.0.0.2/24", mac="00:00:00:00:00:02",
        position="125,50,0", encrypt="wpa2", passwd=STUDENT_ID
    )

    # The access points are joined by a wired link (linear topology).
    net.addLink(ap1, ap2)
    net.setPropagationModel(model="logDistance", exp=3)
    net.configureWifiNodes()

    info("*** Configuring STA1 mobility from AP1 area to AP2 area\n")
    net.startMobility(time=0)
    net.mobility(sta1, "start", time=10, position="25,50,0")
    net.mobility(sta1, "stop", time=20, position="115,50,0")
    net.stopMobility(time=20)

    info("*** Starting network\n")
    net.build()
    net.start()
    info("*** Test commands (run in the Mininet CLI)\n")
    info("sta1 ping -c 5 10.0.0.2\n")
    info(f"udp iperf3 -s -u -p {UDP_PORT}\n")
    info(f"sta1 iperf3 -c 10.0.0.2 -u -b 10M -t 120 -p {UDP_PORT} --get-server-output\n")
    info("*** Use 'sta1 iw dev sta1-wlan0 link' or 'iw dev' to inspect association.\n")
    CLI(net)
    net.stop()

if __name__ == "__main__":
    setLogLevel("info")
    topology()
