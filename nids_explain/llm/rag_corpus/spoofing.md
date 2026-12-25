# SPOOFING: ARP and DNS spoofing

## Definition

In a spoofing attack, the attacker operates under the identity of a victim system to gain illegitimate access to network traffic. This can place the attacker between two devices that communicate, which is called adversary-in-the-middle.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1557, Adversary-in-the-Middle. <https://attack.mitre.org/techniques/T1557/>

## Spoofing attacks in the CICIoT2023 dataset

CICIoT2023 contains two spoofing types: ARP spoofing, labeled MITM-ArpSpoofing, and DNS spoofing. The class does not cover floods that use spoofed source addresses, which belong to the DDOS class.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## ARP spoofing

ARP translates an IPv4 address into the link-layer (MAC) address of a device on the local network. The attacker sends manipulated ARP messages that tie its own MAC address to the IP address of a legitimate device. The victim then sends its traffic to the attacker, who can intercept, modify or block it.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>

## Why ARP spoofing works

ARP is stateless and has no authentication, so devices may accept a false reply and store it in their ARP cache. An attacker can answer a request faster than the real owner of the address, or send an unrequested (gratuitous) ARP reply to all devices on the local segment.

Sources:
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>

## DNS spoofing

DNS spoofing alters entries in the cache of a DNS server so that users are redirected to manipulated or malicious websites. DNS usually sends a query or response in a single unsigned and unencrypted UDP packet, so an attacker who can intercept packets can answer before the real server.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- RFC 3833, Threat Analysis of the Domain Name System. <https://www.rfc-editor.org/rfc/rfc3833>

## Impact

An attacker in the middle can collect credentials, access tokens and session cookies, especially from unencrypted protocols, change data in transit, or stop traffic from reaching its destination.

Sources:
- MITRE ATT&CK T1557, Adversary-in-the-Middle. <https://attack.mitre.org/techniques/T1557/>
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>

## Response

DNSSEC lets a resolver detect forged DNS responses when the signatures are checked. For ARP, compare the MAC addresses in the ARP cache with the known addresses of the devices, because poisoning changes this mapping.

Sources:
- RFC 3833, Threat Analysis of the Domain Name System. <https://www.rfc-editor.org/rfc/rfc3833>
- MITRE ATT&CK T1557.002, ARP Cache Poisoning. <https://attack.mitre.org/techniques/T1557/002/>
