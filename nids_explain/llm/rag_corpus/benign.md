# BENIGN: normal traffic

## Definition

Benign traffic is the legitimate use of the network. In CICIoT2023 it was captured over 16 hours without attacks, both with the devices idle and with people using them. It includes sensor data, requests to smart speakers and video from smart cameras. All devices had their default configuration and contained no malicious scripts. The test network represents a smart home, so this traffic does not cover other environments, such as offices or data centers.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Normal traffic as a baseline

Anomaly-based detection compares current activity with a profile of normal behavior for users, hosts, network connections or applications. The profile is built by observing typical activity over a period of time, usually days and sometimes weeks. Statistical methods then detect significant deviations, for example when web activity uses much more bandwidth than expected. Systems and networks change, so a profile that is not updated eventually becomes inaccurate. The main benefit of this method is that it can detect threats that were not known before.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## False positives

A false positive is benign activity that is reported as malicious. It is common when normal activity differs strongly from the profile, especially in diverse or changing environments. For example, a maintenance task that transfers large files once a month may not have been observed during training, so it can raise an alert when it runs. Many organizations accept more false positives in order to miss fewer attacks, which means that analysts need more time to separate them from real incidents.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## False negatives

A false negative is an attack that the system fails to identify. False positives and false negatives cannot both be eliminated, and reducing one usually increases the other. Attackers also try to avoid detection by changing the format or timing of their activity, or by increasing it slowly so that it looks normal. If malicious activity is included in the training data as normal, the system learns to accept it. A BENIGN prediction is therefore not proof that no attack took place.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## Checking an alert

It is often difficult for analysts to determine why an anomaly-based alert was raised and to confirm that it is accurate, because many events may have contributed to it. A baseline of normal traffic helps to recognize unusual flows and to determine their type and source. It also helps when responding to a sudden surge of legitimate visitors, called a flash crowd, which can look like a DDoS attack. Monitoring should be in place before an incident happens.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>

## Related flow features

Definitions from the feature table of the dataset paper: Rate is the rate of packet transmission in a flow, IAT is the time difference with the previous packet, and flow_duration is the duration of the flow. Tot size, Min, Max, AVG and Std describe packet lengths, and syn_count, ack_count, fin_count and rst_count count the packets with each TCP flag. Normal traffic from sensors, speakers and cameras has values for all of these features, so no single value marks traffic as benign or malicious. The model bases its prediction on the combination of all 28 features over 10 rows.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
