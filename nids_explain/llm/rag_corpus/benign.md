# BENIGN: normal traffic

## Definition

Benign traffic is the legitimate use of the network. In CICIoT2023 it was captured over 16 hours without attacks, with the devices idle and with people using them: sensor data, smart speaker requests and video from smart cameras.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Normal traffic as a baseline

Anomaly-based detection compares current activity with a profile of normal behavior for users, hosts, connections or applications. The profile is built by observing typical activity over a period of time, and it becomes inaccurate as systems and networks change.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## False positives

A false positive is benign activity reported as malicious. It is common when normal activity differs strongly from the profile. A large file transfer that happens once a month can raise an alert because it was not seen during training.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## False negatives

A false negative is an attack that the system fails to identify. False positives and false negatives cannot both be eliminated, and reducing one usually increases the other. A BENIGN prediction is therefore not proof that no attack took place.

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## Checking an alert

It is often difficult to determine why an anomaly-based alert was raised and whether it is accurate. A baseline of normal traffic helps to separate an attack from a legitimate surge of visitors (a flash crowd).

Sources:
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>
- RFC 4732, Internet Denial-of-Service Considerations. <https://www.rfc-editor.org/rfc/rfc4732>
