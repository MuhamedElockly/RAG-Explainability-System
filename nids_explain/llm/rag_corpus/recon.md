# RECON: reconnaissance and scanning

## Definition

Reconnaissance gathers information about a target, often as preparation for another attack. In active scanning, the attacker probes the victim directly through network traffic.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1595, Active Scanning. <https://attack.mitre.org/techniques/T1595/>

## Reconnaissance attacks in the CICIoT2023 dataset

CICIoT2023 contains five reconnaissance types: ping sweep, OS scan, vulnerability scan, port scan and host discovery.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Ping sweep and host discovery

A ping sweep sends ICMP Echo Request packets to a range of IP addresses and uses the replies to find active hosts. Host discovery uses various techniques to find the addresses of devices connected to a network, and is the first step in many attacks.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1595.001, Scanning IP Blocks. <https://attack.mitre.org/techniques/T1595/001/>

## Port scan

A port scan sends packets to various ports of a host and tries to establish connections. The responses show which ports are open, closed or filtered. Attackers use this to list the services that run on remote hosts and network devices.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1046, Network Service Discovery. <https://attack.mitre.org/techniques/T1046/>

## OS scan and vulnerability scan

An OS scan analyzes the responses to network packets, or the behavior of open ports and services, to identify the operating system and its version. A vulnerability scan uses automated tools to find weaknesses, often by collecting software names and versions from server banners and listening ports.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1595.002, Vulnerability Scanning. <https://attack.mitre.org/techniques/T1595/002/>

## What a scan means for the defender

Reconnaissance may indicate that an attack is imminent: some attack tools and worms scan hosts and ports to choose their targets. Scans are also very frequent on the Internet, so detection is often performed mainly on protected internal networks.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## Response

An intrusion prevention system may block the reconnaissance and notify administrators, who can then adjust other security controls. The results of a scan can lead to exploitation of exposed services, so check which services answered the scan.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>
- MITRE ATT&CK T1595, Active Scanning. <https://attack.mitre.org/techniques/T1595/>
