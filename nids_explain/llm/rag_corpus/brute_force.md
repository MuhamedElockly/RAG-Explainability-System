# BRUTE_FORCE: password guessing

## Definition

A brute-force attack submits many passwords or passphrases in order to gain access to a system. The guessing is systematic and repetitive, and is made against a service that checks the credentials or offline against stolen password hashes.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1110, Brute Force. <https://attack.mitre.org/techniques/T1110/>

## Brute-force attacks in the CICIoT2023 dataset

CICIoT2023 contains one brute-force type, the dictionary attack. It tries the words of a predefined list one after another until the correct password is found.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Browser hijacking in this class

This system groups the BrowserHijacking label under BRUTE_FORCE, while the authors of CICIoT2023 list it as a web-based attack. Browser hijacking changes browser settings, such as the home page or search engine, to redirect the user or show unwanted advertising. A BRUTE_FORCE prediction can therefore also refer to this behavior.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Commonly targeted services

Password guessing usually targets management services on common ports: SSH (22), Telnet (23), FTP (21), SMB (139 and 445), LDAP (389), Kerberos (88), RDP (3389), HTTP and HTTPS (80 and 443), MySQL (3306) and VNC (5900). Web login pages are attacked with GET and POST requests.

Sources:
- MITRE ATT&CK T1110.001, Password Guessing. <https://attack.mitre.org/techniques/T1110/001/>
- OWASP, Brute Force Attack. <https://owasp.org/www-community/attacks/Brute_force_attack>

## Password spraying

Password spraying tries one password, or a short list of common ones, against many accounts. This avoids the lockout that many attempts on a single account would cause. Attackers may also slow the attempts down to stay below alert thresholds.

Sources:
- MITRE ATT&CK T1110.003, Password Spraying. <https://attack.mitre.org/techniques/T1110/003/>

## Signs of an attack

Guessing can cause numerous authentication failures and account lockouts, depending on the login policy. The number of failed logins for a host is one of the behaviors an intrusion detection system can compare with a normal profile.

Sources:
- MITRE ATT&CK T1110.001, Password Guessing. <https://attack.mitre.org/techniques/T1110/001/>
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## Response

Repeated authentication failures on the targeted service support the prediction. Brute-force attacks are often mounted where no account lockout policy is in place, so review that policy.

Sources:
- MITRE ATT&CK T1110.001, Password Guessing. <https://attack.mitre.org/techniques/T1110/001/>
- OWASP, Brute Force Attack. <https://owasp.org/www-community/attacks/Brute_force_attack>
