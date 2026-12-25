# DDOS: distributed denial of service

## Definition

A distributed denial-of-service (DDoS) attack uses many sources to make a system or network unavailable to its users. The sources are often compromised machines coordinated as a botnet, each sending a flood of traffic or requests at the same time. Many sources can produce far more traffic than one, and they are harder to trace and block. The targets include websites, email services, DNS and web applications. The consequences are service outages, financial losses and damage to reputation. Attackers have used DDoS for political purposes, for extortion and to distract from other malicious activity.

Sources:
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>
- MITRE ATT&CK T1498, Network Denial of Service. <https://attack.mitre.org/techniques/T1498/>

## DDoS attacks in the CICIoT2023 dataset

In CICIoT2023, IoT devices attack other IoT devices. For the DDoS scenarios, several Raspberry Pi devices flood the targets together, controlled through an SSH-based master-client configuration. The dataset contains twelve DDoS types: ACK fragmentation, UDP flood, SlowLoris, ICMP flood, RST-FIN flood, PSH-ACK flood, HTTP flood, UDP fragmentation, ICMP fragmentation, TCP flood, SYN flood and synonymous IP flood. The traffic captured during each attack was labeled as belonging to that attack.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Three categories of attack

CISA divides these attacks into three categories. Volume-based attacks consume the available bandwidth or system resources with a massive amount of traffic. Protocol-based attacks exploit weaknesses in network protocols and typically target layers 3 and 4 of the OSI model, the network and transport layers. Application-layer attacks target layer 7 and consume the processing power of a specific application. The categories are not mutually exclusive: attackers can combine several techniques in one attack.

Sources:
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>

## Volumetric floods: UDP, ICMP and TCP

A direct flood sends a high volume of packets toward the target network until its bandwidth is exhausted. For example, 10 Gbps of traffic can be sent to a server whose network has a 1 Gbps connection. Almost any protocol can be used. Stateless protocols such as UDP and ICMP are common, and TCP can be used as well. When very many systems take part, each one needs to send only a small amount of traffic, and it becomes very difficult to distinguish the attack from legitimate clients. On a congested link, legitimate traffic suffers high packet loss.

Sources:
- MITRE ATT&CK T1498, Network Denial of Service. <https://attack.mitre.org/techniques/T1498/>
- MITRE ATT&CK T1498.001, Direct Network Flood. <https://attack.mitre.org/techniques/T1498/001/>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>

## TCP flag floods: SYN, RST-FIN and PSH-ACK

These floods abuse the TCP control flags. A SYN flood sends many SYN packets without completing the handshake, so the victim fills its memory with half-open connections. An RST-FIN flood continuously sends RST-FIN packets to the target to degrade its networking. A PSH-ACK flood overloads a server with PUSH and ACK requests. An ACK flood uses packets that belong to no real connection: the victim has to check which connection each packet belongs to, and this can use up its CPU time.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>
- RFC 4987, TCP SYN Flooding Attacks and Common Mitigations. <https://www.rfc-editor.org/rfc/rfc4987>

## Fragmentation attacks

Fragmentation attacks send packets split into fragments. ACK fragmentation uses a relatively small number of maximum-sized packets to disturb the network. In many cases routers, firewalls and intrusion prevention systems let the fragments pass because they do not reassemble them. UDP fragmentation is a special UDP flood that consumes more bandwidth while using fewer packets. ICMP fragmentation sends identical fragmented IP packets, each carrying a portion of a fragmented ICMP message.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Application-layer attacks: HTTP flood and SlowLoris

An HTTP flood sends a large number of HTTP requests to overwhelm a web server or the application behind it. It relies on raw volume to exhaust a resource that the software needs. SlowLoris works differently: it keeps connections to the web server open with partial HTTP requests. Applications accept only a limited number of simultaneous connections, so occupying them can block other users. Application-layer attacks consume the capacity of the application and do not need to saturate the network.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1499.002, Service Exhaustion Flood. <https://attack.mitre.org/techniques/T1499/002/>
- MITRE ATT&CK T1499, Endpoint Denial of Service. <https://attack.mitre.org/techniques/T1499/>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>

## Spoofed sources and synonymous IP flood

Attackers may use the real addresses of the attacking systems or spoof the source addresses. Spoofing makes the traffic harder to trace and reduces the effect of filtering by source address. In a synonymous IP flood, a very large number of manipulated TCP SYN packets carry the target address as both source and destination, so the server spends its resources on processing them. For this reason, the source addresses seen in an attack do not always identify the attacker.

Sources:
- MITRE ATT&CK T1498, Network Denial of Service. <https://attack.mitre.org/techniques/T1498/>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Related flow features

Definitions from the feature table of the dataset paper: Rate is the rate of packet transmission in a flow, and IAT is the time difference with the previous packet. syn_count, fin_count, rst_count and ack_count are the numbers of packets with that TCP flag set in the same flow, and fin_flag_number and rst_flag_number give the flag values. Protocol Type identifies the protocol, such as TCP, UDP or ICMP. Header_Length, Tot size, Min, Max and AVG describe packet lengths. TCP flag floods involve the flag features, and volumetric floods involve the rate and timing features. One feature alone does not prove an attack.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Signs of an attack

The most common symptom is a website or service that suddenly becomes slow or unavailable. Other signs are a sudden increase in network traffic or congestion, a high volume of traffic aimed at one resource or URL, a sustained rise in CPU, memory or bandwidth use, and frequent crashes without an apparent reason. Other services, such as DNS servers and firewalls, may also become hard to reach. A baseline of normal traffic, recorded before an attack, makes these deviations visible and helps to determine the type and source of the unusual flows.

Sources:
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>

## Response

Confirm the attack with network monitoring and traffic analysis, then start the incident response plan. Contact the internet service provider or hosting provider, which may be able to reroute or filter the traffic. Record timestamps, IP addresses, packet captures and logs as evidence. Use rate limits or access control lists against suspicious addresses and protocols, and activate a DDoS protection service if one is available. When the flood exceeds the capacity of the connection, it usually has to be filtered upstream, before it reaches the network.

Sources:
- CISA, FBI and MS-ISAC, Understanding and Responding to Distributed Denial-of-Service Attacks, 2024. <https://www.cisa.gov/sites/default/files/2024-03/understanding-and-responding-to-distributed-denial-of-service-attacks_508c.pdf>
- MITRE ATT&CK T1498.001, Direct Network Flood. <https://attack.mitre.org/techniques/T1498/001/>
