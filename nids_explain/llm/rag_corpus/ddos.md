# DDOS: distributed denial of service

## Definition

A distributed denial-of-service (DDoS) attack uses many sources to make a system or network unavailable to its users. The sources are often compromised machines coordinated as a botnet, each sending a flood of traffic or requests at the same time. Many sources can produce far more traffic than one, and they are harder to trace and block.

Sources:
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>
- MITRE ATT&CK T1498, Network Denial of Service. <https://attack.mitre.org/techniques/T1498/>

## DDoS attacks in the CICIoT2023 dataset

In CICIoT2023, several Raspberry Pi devices attack IoT devices together. The dataset contains twelve DDoS types: ACK fragmentation, UDP flood, SlowLoris, ICMP flood, RST-FIN flood, PSH-ACK flood, HTTP flood, UDP fragmentation, ICMP fragmentation, TCP flood, SYN flood and synonymous IP flood.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Volumetric floods: UDP, ICMP and TCP

A direct flood sends a high volume of packets toward the target network until its bandwidth is exhausted. Almost any protocol can be used. Stateless protocols such as UDP and ICMP are common, and TCP can be used as well. On a congested link, legitimate traffic suffers high packet loss.

Sources:
- MITRE ATT&CK T1498.001, Direct Network Flood. <https://attack.mitre.org/techniques/T1498/001/>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>

## TCP flag floods: SYN, RST-FIN and PSH-ACK

A SYN flood sends many SYN packets without completing the handshake, so the victim fills its memory with half-open connections. An RST-FIN flood continuously sends RST-FIN packets to the target to degrade its networking. A PSH-ACK flood overloads a server with PUSH and ACK requests. An ACK flood uses packets that belong to no real connection, and the victim spends CPU time looking up each one.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>
- RFC 4987, TCP SYN Flooding Attacks and Common Mitigations. <https://www.rfc-editor.org/rfc/rfc4987>

## Fragmentation attacks

ACK fragmentation uses a relatively small number of maximum-sized packets. The fragments often pass routers, firewalls and intrusion prevention systems because these do not reassemble them. UDP fragmentation is a UDP flood that consumes more bandwidth with fewer packets. ICMP fragmentation sends identical fragmented IP packets that carry part of an ICMP message.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Application-layer attacks: HTTP flood and SlowLoris

An HTTP flood sends a large number of HTTP requests to overwhelm a web server or the application behind it. SlowLoris keeps connections to a web server open with partial HTTP requests. Application-layer attacks consume the processing power of the application instead of saturating the network.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1499.002, Service Exhaustion Flood. <https://attack.mitre.org/techniques/T1499/002/>
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>

## Spoofed sources and synonymous IP flood

Attackers may spoof source addresses to hide the origin of the traffic, which makes filtering by source address less effective. In a synonymous IP flood, manipulated TCP SYN packets carry the target address as both source and destination, so the server spends its resources on processing them.

Sources:
- MITRE ATT&CK T1498, Network Denial of Service. <https://attack.mitre.org/techniques/T1498/>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Signs of an attack

Possible signs are a sudden increase in traffic, unusual traffic patterns such as a high volume aimed at one resource, sustained high CPU, memory or bandwidth use, and services that become slow or unavailable. A baseline of normal traffic makes these deviations visible.

Sources:
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>

## Response

Confirm the attack with network monitoring and traffic analysis, start the incident response plan, and contact the internet service provider or DDoS protection service. When the flood exceeds the capacity of the connection, it usually has to be filtered upstream.

Sources:
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>
- MITRE ATT&CK T1498.001, Direct Network Flood. <https://attack.mitre.org/techniques/T1498/001/>
