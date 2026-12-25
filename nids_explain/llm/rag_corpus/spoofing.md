# SPOOFING: ARP and DNS spoofing

## Definition

In a spoofing attack, the attacker operates under the identity of a victim system to gain illegitimate access to network traffic. The purpose includes gaining access to systems, stealing data and spreading malware. Spoofing can place the attacker between two devices that communicate, which is called adversary-in-the-middle. The attacker abuses features of common protocols that decide where traffic flows, such as ARP and DNS, and forces a device to communicate through a system under the attacker's control.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1557, Adversary-in-the-Middle. <https://attack.mitre.org/techniques/T1557/>

## Spoofing attacks in the CICIoT2023 dataset

CICIoT2023 contains two spoofing types: ARP spoofing, labeled MITM-ArpSpoofing, and DNS spoofing. ARP spoofing works on the local network and changes which device receives the traffic. DNS spoofing changes the address that a name leads to. The class does not cover floods that manipulate source addresses, such as the synonymous IP flood, which belongs to the DDOS class.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## ARP spoofing

ARP translates an IPv4 address into the link-layer (MAC) address of a device on the local network. A device that needs an address broadcasts a request, the owner replies with its MAC address, and the answer is stored in the ARP cache. In ARP spoofing, the attacker sends manipulated ARP messages that tie its own MAC address to the IP address of a legitimate device. The victim then sends its traffic to the attacker, who can intercept, modify or block it.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>

## Why ARP spoofing works

ARP is stateless and does not require authentication, so devices may wrongly add or update an address in their ARP cache. The attacker has two ways to use this. It can wait for an ARP request and answer faster than the real owner of the address. It can also send an unrequested (gratuitous) ARP reply that announces the ownership of an IP address to all devices on the local network segment. In both cases the victim believes that it communicates with the intended device.

Sources:
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>

## DNS spoofing

DNS spoofing alters entries in the cache of a DNS server, so that users are redirected to manipulated or malicious websites. This lets attackers steal information and spread malware. DNS usually sends a whole query or response in a single unsigned and unencrypted UDP packet. An attacker who can intercept packets on a shared network can therefore send a false response that arrives before the real one. An attacker who cannot intercept them may try to guess the query ID and port, which is harder but does not require access to the network path.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- RFC 3833, Threat Analysis of the Domain Name System. <https://www.rfc-editor.org/rfc/rfc3833>

## Impact

An attacker in the middle can collect information that passes through the connection. Credentials sent over unencrypted protocols are especially exposed, and access tokens and session cookies can also be stolen. The attacker can change data in transit, redirect users to other sites and deliver additional malware. The same position can be used to stop traffic from reaching its destination, to weaken defenses or support a denial of service. Attackers may also negotiate a weaker version of an encryption protocol.

Sources:
- MITRE ATT&CK T1557, Adversary-in-the-Middle. <https://attack.mitre.org/techniques/T1557/>
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>

## Related flow features

Definitions from the feature table of the dataset paper: Protocol Type identifies the protocol of the packets, such as TCP or UDP. IAT is the time difference with the previous packet, and Rate is the rate of packet transmission in a flow. Duration is the time-to-live value (TTL) of the packets, not a length of time. Header_Length, Tot size, Min, Max and AVG describe packet lengths. The original dataset also has ARP and DNS indicators, but they are not among the 28 features selected for this model. The model therefore sees spoofing only through indirect features.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Response

For ARP spoofing, compare the MAC addresses stored in the ARP cache with the known addresses of the devices, starting with the gateway, because poisoning changes this mapping. For DNS spoofing, compare the answers of the resolver with those of a trusted server. DNSSEC lets a resolver detect forged responses when it checks the signatures, because it protects DNS data from the zone administrator to the application. Treat credentials that were sent over unencrypted protocols during the incident as exposed.

Sources:
- RFC 3833, Threat Analysis of the Domain Name System. <https://www.rfc-editor.org/rfc/rfc3833>
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>
