# MIRAI: IoT botnet attacks

## Definition

Mirai is malware that infects IoT devices and joins them into a botnet used for DDoS attacks. The affected devices were mainly home routers, network cameras and digital video recorders. The botnet peaked at about 600,000 infections in late 2016.

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>

## Mirai attacks in the CICIoT2023 dataset

CICIoT2023 contains three flood variants of Mirai. GREIP flood sends encapsulated packets inside GRE, with random inner addresses and ports and real outer addresses. GREETH flood is similar but uses encapsulation based on the Ethernet header. UDPPlain floods the target with UDP packets that repeat a packet segment and carry a different payload each time.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Scanning and infection

Mirai sends TCP SYN probes to pseudorandom IPv4 addresses on Telnet ports 23 and 2323. When a device answers, it tries to log in with username and password pairs from a list of 62 default credentials. After a successful login, it reports the device to a server, and a loader installs the malware. Later variants also scanned TCP port 7547 on routers.

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>

## Command and control

An infected device listens for attack commands from a command-and-control server and keeps scanning for new victims at the same time. The malware does not survive a reboot, but a device with an unchanged default password can be infected again quickly.

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>

## Types of flood launched by Mirai

In a study of 15,194 Mirai attack commands, about a third were volumetric, 40% aimed at exhausting TCP state and a third were application-layer attacks. They included HTTP, UDP, ACK, SYN, GRE-IP and GRE-Ethernet floods. Only 2.8% relied on bandwidth amplification.

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>

## Difference from other DDoS classes

Mirai attacks are DDoS attacks, so their traffic can resemble the DDOS class. In CICIoT2023 the MIRAI class covers only the GREIP, GREETH and UDPPlain floods. A MIRAI prediction means the traffic resembles these floods. It does not prove that a device is infected with Mirai.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Response

Disconnect an infected device from the network, reboot it to clear the malware from memory, and change the default password before reconnecting it. Monitor TCP ports 23 and 2323 for attempts to control devices over Telnet, look for suspicious traffic on port 48101, and disable UPnP on routers unless it is needed.

Sources:
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>
