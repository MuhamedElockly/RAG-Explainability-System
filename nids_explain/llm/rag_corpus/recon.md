# RECON: reconnaissance and scanning

## Definition

Reconnaissance gathers information about a target, often as preparation for another attack. In active scanning, the attacker probes the victim directly through network traffic, unlike forms of reconnaissance that involve no direct interaction. The information collected includes which addresses are in use, which services run on a host and which software versions they use. It can lead to further reconnaissance, to the preparation of tools or to initial access, for example through a vulnerable public application.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1595, Active Scanning. <https://attack.mitre.org/techniques/T1595/>
- MITRE ATT&CK T1595.001, Scanning IP Blocks. <https://attack.mitre.org/techniques/T1595/001/>

## Reconnaissance attacks in the CICIoT2023 dataset

CICIoT2023 contains five reconnaissance types: ping sweep, OS scan, vulnerability scan, port scan and host discovery. They answer different questions about the network. Ping sweep and host discovery look for active devices, a port scan looks for open ports, an OS scan identifies the operating system, and a vulnerability scan looks for weaknesses that can be exploited. The scans are launched against the IoT devices of the test network.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Ping sweep and host discovery

A ping sweep sends a series of ICMP Echo Request packets to a range of IP addresses and analyzes the Echo Reply packets to find which hosts are active. Host discovery has the same purpose but uses various techniques to find the addresses of the devices connected to a network. It is the first step in many attacks. Attackers may scan whole blocks of addresses, because public addresses are often allocated to organizations as a block or a sequential range.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1595.001, Scanning IP Blocks. <https://attack.mitre.org/techniques/T1595/001/>

## Port scan

A port scan sends a series of packets to various ports of a host and tries to establish connections. The responses show which ports are open, closed or filtered. Attackers use this to list the services that run on remote hosts and on network infrastructure devices, including services that may be vulnerable to remote exploitation. Scanning tools are commonly brought onto a compromised system for this purpose, so a port scan can also come from inside the network.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1046, Network Service Discovery. <https://attack.mitre.org/techniques/T1046/>

## OS scan and vulnerability scan

An OS scan, also called fingerprinting, identifies the type and version of the operating system on a host. It analyzes the responses to network packets or the behavior of open ports and services. A vulnerability scan uses automated tools to find security weaknesses. It typically collects software names and version numbers from server banners, listening ports and other network artifacts, and checks whether the configuration matches a specific exploit that the attacker may want to use.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1595.002, Vulnerability Scanning. <https://attack.mitre.org/techniques/T1595/002/>

## What a scan means for the defender

Reconnaissance may indicate that an attack is imminent. Some attack tools and forms of malware, particularly worms, scan hosts and ports to choose the targets of their next attacks. Scans are also very frequent on the Internet, so detection is often performed mainly on protected internal networks, where a scan is more significant. A RECON prediction does not show that a system was compromised. It shows that the traffic resembles an attempt to collect information.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## Related flow features

Definitions from the feature table of the dataset paper: syn_count and rst_count are the numbers of packets with the SYN or RST flag set in the same flow, and ack_count and fin_count count other flags. Protocol Type separates ICMP, used by a ping sweep, from TCP and UDP. flow_duration is the duration of the flow, Number is its number of packets, and IAT is the time difference with the previous packet. Tot size, Min and Max describe packet lengths. A port scan tries to establish connections, so the TCP flag features are relevant to it. The features do not show how many hosts or ports were contacted.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Response

An intrusion prevention system may be able to block the reconnaissance and notify the administrators, who can then change other security controls to prevent related incidents. Find the source of the scan and the hosts that it reached. A scan from an internal device deserves particular attention, because attackers use tools on compromised systems to scan the internal network. Check which services answered, and whether they need to be reachable, since exposed services can later be used for initial access.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>
- MITRE ATT&CK T1046, Network Service Discovery. <https://attack.mitre.org/techniques/T1046/>
- MITRE ATT&CK T1595, Active Scanning. <https://attack.mitre.org/techniques/T1595/>
