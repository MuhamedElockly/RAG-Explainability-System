# MIRAI: IoT botnet attacks

## Definition

Mirai is self-propagating malware that infects IoT devices and joins them into a botnet used for DDoS attacks. The infected devices were mainly home routers, network cameras and digital video recorders. The botnet infected nearly 65,000 devices in its first 20 hours and reached a peak of about 600,000 infections in late 2016. Its attack on the Krebs on Security website in September 2016 exceeded 620 Gbps. The source code was then published, which opened the door to many variants. Mirai is an evolution of an earlier malware family, BASHLITE.

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>

## Mirai attacks in the CICIoT2023 dataset

CICIoT2023 contains three flood variants of Mirai. GREIP flood sends encapsulated packets inside GRE, with random inner addresses and ports and real outer addresses. GREETH flood is similar, but its encapsulation is based on the Ethernet header. UDPPlain floods the target with UDP packets that repeat a packet segment and carry a different payload each time. The dataset covers the flooding behavior of the botnet and uses a special Mirai configuration on several Raspberry Pi devices.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Scanning and infection

Mirai first scans quickly by sending TCP SYN probes to pseudorandom IPv4 addresses on Telnet ports 23 and 2323. When a device answers, it tries to log in with 10 username and password pairs chosen at random from a list of 62 default credentials. After a successful login, it sends the address and credentials of the device to a report server. A separate loader program then logs in, identifies the system and installs malware for its architecture. A later variant scanned TCP port 7547 to exploit a vulnerability in broadband routers.

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>

## Command and control

An infected device listens for attack commands from a command-and-control server and keeps scanning for new victims at the same time. The malware hides by deleting its downloaded file and changing its process name. It also stops other processes that use TCP ports 22 and 23, and competing malware. It exists only in memory, so it does not survive a reboot. A device that still has its default password can, however, be infected again quickly.

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>

## Types of flood launched by Mirai

A study of 15,194 Mirai attack commands found a balanced mix: 32.8% were volumetric, 39.8% aimed at exhausting TCP state and 34.5% were application-layer attacks. The most frequent were HTTP, UDP-plain, UDP, ACK and SYN floods, followed by GRE-IP floods. Only 2.8% relied on bandwidth amplification. The attacks targeted 5,046 victims, among them game servers, telecom companies and anti-DDoS providers. The most frequently attacked ports were 80 (HTTP) and 53 (DNS).

Sources:
- Antonakakis et al., Understanding the Mirai Botnet, USENIX Security 2017. <https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-antonakakis.pdf>

## Difference from other DDoS classes

Mirai attacks are DDoS attacks, so their traffic can resemble the DDOS class. In CICIoT2023, the MIRAI class covers only the GREIP, GREETH and UDPPlain floods, and other UDP floods are labeled DDOS or DOS. A MIRAI prediction means that the traffic resembles these three floods. It does not prove that a device is infected with Mirai. The scanning phase of the botnet is not part of this class.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Related flow features

Definitions from the feature table of the dataset paper: Protocol Type identifies the protocol of the packets, and the GRE floods and the UDP flood use different protocols. Rate is the rate of packet transmission in a flow, and IAT is the time difference with the previous packet. Header_Length is the header length, and Tot size, Min, Max, AVG and Std describe packet lengths. Encapsulated packets carry additional headers, so header and length features are relevant to the GRE floods. The same features also describe other floods, so they do not identify Mirai on their own.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Response

Disconnect an infected device from the network, reboot it to clear the malware from memory, and change the default password to a strong one before reconnecting it. Monitor TCP ports 23 and 2323 for attempts to control devices over Telnet, and look for suspicious traffic on port 48101, which infected devices often use to send results to the attacker. Disable UPnP on routers unless it is absolutely necessary. To prevent infection, change all default passwords, because default credentials are easily found on the Internet.

Sources:
- CISA Alert TA16-288A, Heightened DDoS Threat Posed by Mirai and Other Botnets. <https://www.cisa.gov/news-events/alerts/2016/10/14/heightened-ddos-threat-posed-mirai-and-other-botnets>
