#!/usr/bin/env python3
"""
Task 2: ONOS-controlled ring topology.
Replace ONOS_IP with the controller address used in your lab.
After startup, activate ONOS reactive forwarding (org.onosproject.fwd)
if it is not already active. Confirm the OpenFlow port (commonly 6653).
"""
from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel, info

ONOS_IP = "127.0.0.1"  # Replace with the ONOS controller IP if remote.
ONOS_PORT = 6653

def topology():
    net = Mininet(controller=None, switch=OVSSwitch, link=TCLink,
                  autoSetMacs=True, build=False)
    c0 = net.addController("c0", controller=RemoteController,
                           ip=ONOS_IP, port=ONOS_PORT)

    # Seven switches: six lecture rooms and the server room.
    switches = [net.addSwitch(f"s{i}", protocols="OpenFlow13")
                for i in range(1, 8)]
    for i in range(7):
        net.addLink(switches[i], switches[(i + 1) % 7],
                    cls=TCLink, bw=100, delay="2ms")

    hosts = []
    for i in range(1, 7):
        h = net.addHost(f"h{i}", ip=f"172.16.0.{i}/16",
                        mac=f"00:00:00:00:01:{i:02x}")
        hosts.append(h)
        net.addLink(h, switches[i-1], cls=TCLink, bw=100)

    srv1 = net.addHost("server1", ip="172.16.0.101/16",
                       mac="00:00:00:00:02:01")
    srv2 = net.addHost("server2", ip="172.16.0.102/16",
                       mac="00:00:00:00:02:02")
    net.addLink(srv1, switches[6], cls=TCLink, bw=100)
    net.addLink(srv2, switches[6], cls=TCLink, bw=100)

    info("*** Building and starting ONOS-controlled ring\n")
    net.build()
    c0.start()
    for sw in switches:
        sw.start([c0])
    net.waitConnected(timeout=30)
    info("*** Check ONOS GUI and ensure forwarding application is active.\n")
    info("*** Example test: h1 ping -c 4 server1\n")
    info("*** TCP server: server1 iperf3 -s -p REPLACE_PORT\n")
    info("*** TCP client: h1 iperf3 -c 172.16.0.101 -p REPLACE_PORT -t 120 -i 10\n")
    CLI(net)
    net.stop()

if __name__ == "__main__":
    setLogLevel("info")
    topology()
