# Simple QoS Priority Controller

This project implements a simple QoS priority controller using SDN (Software-Defined Networking) with Ryu controller and Mininet simulation.

## Requirements

- Python 3.10
- Ryu SDN Controller
- Scapy
- Mininet

## Installation

1. Install Python packages: pip install -r requirements.txt
2. Install Mininet: sudo apt install mininet

## Usage

1. Run the controller: ryu-manager controller.py
2. In another terminal, run the topology: python topology.py

## Description

The controller identifies traffic types based on destination ports:
- VoIP: port 5060 (priority 3, high)
- HTTP: port 80 (priority 2, medium)
- FTP: port 21 (priority 1, low)

It installs OpenFlow rules to set queues accordingly, prioritizing traffic.

The topology sets up queues with different bandwidth limits to simulate priority effects.

Run ping to test connectivity.

For latency measurement, you can use iperf or custom scripts to generate traffic and measure delays.