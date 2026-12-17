#!/usr/bin/env python3
"""
Task 3: Three-switch Mininet topology with two hosts and NAT internet access.
The static website must first be deployed to Render from a GitHub repository.
"""
from mininet.net import Mininet
from mininet.node import Controller
from mininet.nodelib import NAT
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel, info

def topology():
    net = Mininet(controller=Controller, link=TCLink, build=False)
    net.addController("c0")
    h1 = net.addHost("h1", ip="10.0.0.1/24")
    h2 = net.addHost("h2", ip="10.0.0.2/24")
    s1 = net.addSwitch("s1")
    s2 = net.addSwitch("s2")
    s3 = net.addSwitch("s3")

    net.addLink(h1, s1)
    net.addLink(h2, s1)
    net.addLink(s1, s2)
    net.addLink(s2, s3)

    # NAT provides outbound connectivity through the host machine.
    nat = net.addNAT("nat0", connect=s3)
    net.build()
    net.start()
    nat.configDefault()
    info("*** In h1 xterm, test internet and the deployed Render website:\n")
    info("ping -c 4 1.1.1.1\n")
    info("curl -I https://YOUR-SITE.onrender.com\n")
    info("curl https://YOUR-SITE.onrender.com\n")
    CLI(net)
    net.stop()

if __name__ == "__main__":
    setLogLevel("info")
    topology()
