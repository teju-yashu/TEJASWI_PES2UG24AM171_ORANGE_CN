from mininet.net import Mininet
from mininet.node import Controller, RemoteController, OVSController
from mininet.node import CPULimitedHost, Host, Node
from mininet.node import OVSKernelSwitch, UserSwitch
from mininet.node import IVSSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel, info
from mininet.link import TCLink, Intf
from mininet.topo import Topo
import time

class QoSTopo(Topo):
    def build(self):
        # Add hosts
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')
        h4 = self.addHost('h4')
        # Add switch
        s1 = self.addSwitch('s1', protocols='OpenFlow13')
        # Add links with bandwidth
        self.addLink(h1, s1, cls=TCLink, bw=10)
        self.addLink(h2, s1, cls=TCLink, bw=10)
        self.addLink(h3, s1, cls=TCLink, bw=10)
        self.addLink(h4, s1, cls=TCLink, bw=10)

def run():
    topo = QoSTopo()
    net = Mininet(topo=topo, controller=None)
    # Add remote controller
    c0 = net.addController('c0', controller=RemoteController, ip='127.0.0.1', port=6633)
    net.start()
    # Configure queues on switch s1
    s1 = net.get('s1')
    # Set up QoS with queues: low priority (1), medium (2), high (3)
    # Using linux-htb with different max-rates
    s1.cmd('ovs-vsctl -- set Port s1-eth1 qos=@newqos -- --id=@newqos create QoS type=linux-htb other-config:max-rate=10000000 queues=1=@q1,2=@q2,3=@q3 -- --id=@q1 create Queue other-config:min-rate=1000000 other-config:max-rate=2000000 -- --id=@q2 create Queue other-config:min-rate=2000000 other-config:max-rate=5000000 -- --id=@q3 create Queue other-config:min-rate=5000000 other-config:max-rate=10000000')
    s1.cmd('ovs-vsctl -- set Port s1-eth2 qos=@newqos2 -- --id=@newqos2 create QoS type=linux-htb other-config:max-rate=10000000 queues=1=@q12,2=@q22,3=@q32 -- --id=@q12 create Queue other-config:min-rate=1000000 other-config:max-rate=2000000 -- --id=@q22 create Queue other-config:min-rate=2000000 other-config:max-rate=5000000 -- --id=@q32 create Queue other-config:min-rate=5000000 other-config:max-rate=10000000')
    s1.cmd('ovs-vsctl -- set Port s1-eth3 qos=@newqos3 -- --id=@newqos3 create QoS type=linux-htb other-config:max-rate=10000000 queues=1=@q13,2=@q23,3=@q33 -- --id=@q13 create Queue other-config:min-rate=1000000 other-config:max-rate=2000000 -- --id=@q23 create Queue other-config:min-rate=2000000 other-config:max-rate=5000000 -- --id=@q33 create Queue other-config:min-rate=5000000 other-config:max-rate=10000000')
    s1.cmd('ovs-vsctl -- set Port s1-eth4 qos=@newqos4 -- --id=@newqos4 create QoS type=linux-htb other-config:max-rate=10000000 queues=1=@q14,2=@q24,3=@q34 -- --id=@q14 create Queue other-config:min-rate=1000000 other-config:max-rate=2000000 -- --id=@q24 create Queue other-config:min-rate=2000000 other-config:max-rate=5000000 -- --id=@q34 create Queue other-config:min-rate=5000000 other-config:max-rate=10000000')
    # Wait for controller to connect
    time.sleep(5)
    # Test ping
    info('*** Testing connectivity\n')
    net.pingAll()
    # CLI
    CLI(net)
    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run()