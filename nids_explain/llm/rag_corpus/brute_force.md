# BRUTE_FORCE: password guessing

## Definition

A brute-force attack submits many passwords or passphrases in order to gain access to a system. The attacker does not know the password and guesses it with a systematic, repetitive method. The guesses can be made against a service that checks the credentials, or offline against password hashes that were obtained earlier. Only the first form produces repeated login traffic on the network. Brute force can be used to enter a network for the first time, or later in a breach with information that was already collected.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1110, Brute Force. <https://attack.mitre.org/techniques/T1110/>

## Brute-force attacks in the CICIoT2023 dataset

CICIoT2023 contains one brute-force type, the dictionary attack. It repeatedly tries words from a predefined list, obtained from various sources, until the correct password is found. An attacker may use the words as they are or with changes to them. A dictionary attack is more efficient than a traditional brute-force attack, which tries all combinations of given classes of characters, such as letters, digits and special characters.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- OWASP, Brute Force Attack. <https://owasp.org/www-community/attacks/Brute_force_attack>

## Browser hijacking in this class

This system groups the BrowserHijacking label under BRUTE_FORCE, while the authors of CICIoT2023 list it as a web-based attack. Browser hijacking modifies the settings of a web browser, such as the home page, the default search engine or the bookmarks. It redirects the user to another website or shows unwanted advertising, in order to earn advertising revenue or steal personal information. A BRUTE_FORCE prediction can therefore also refer to this behavior and does not always mean password guessing.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Commonly targeted services

Password guessing usually targets management services on commonly used ports. Examples are SSH (22), Telnet (23), FTP (21), SMB (139 and 445), LDAP (389), Kerberos (88), RDP (3389), HTTP and HTTPS (80 and 443), MySQL (3306) and VNC (5900). Single sign-on services, cloud applications and email services that are reachable from outside are also targeted. Web login pages are usually attacked with GET and POST requests. The same method can be used to discover hidden pages of a web application.

Sources:
- MITRE ATT&CK T1110.001, Password Guessing. <https://attack.mitre.org/techniques/T1110/001/>
- OWASP, Brute Force Attack. <https://owasp.org/www-community/attacks/Brute_force_attack>

## Password spraying

Password spraying tries one password, or a short list of commonly used passwords, against many different accounts. This avoids the account lockout that many attempts on a single account would normally cause. The passwords may be chosen to match the complexity rules of the organization. Attackers may deliberately slow the attempts down to stay below the thresholds that trigger an alert. A low rate of login attempts therefore does not rule out an attack.

Sources:
- MITRE ATT&CK T1110.003, Password Spraying. <https://attack.mitre.org/techniques/T1110/003/>

## Signs of an attack

Password guessing can cause numerous authentication failures and account lockouts, depending on the login failure policy of the organization. The number of failed login attempts for a host is one of the behaviors that an anomaly-based detection system can compare with a profile of normal activity. When the attempts are spread over many accounts or slowed down, the failures for each account stay low, so they should be examined across all accounts.

Sources:
- MITRE ATT&CK T1110.001, Password Guessing. <https://attack.mitre.org/techniques/T1110/001/>
- MITRE ATT&CK T1110.003, Password Spraying. <https://attack.mitre.org/techniques/T1110/003/>
- NIST SP 800-94, Guide to Intrusion Detection and Prevention Systems. <https://doi.org/10.6028/NIST.SP.800-94>

## Related flow features

Definitions from the feature table of the dataset paper: SSH indicates whether the application-layer protocol is SSH, a service that is often targeted by password guessing. TCP indicates whether the transport protocol is TCP. flow_duration is the duration of the flow, Number is its number of packets, and IAT is the time difference with the previous packet. ack_count, syn_count and fin_count are the numbers of packets with that flag set in the same flow. Tot size, AVG and Variance describe packet lengths. The features do not show whether a login failed or succeeded.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Response

Check the authentication records of the targeted service. Repeated failures from the same source, or across many accounts, support the prediction. Find out whether any login succeeded during the same period, because valid credentials are the goal of the attack. Brute-force attacks are often mounted where no account lockout policy is in place, so review that policy. Management services such as SSH, Telnet and RDP are common targets, so check whether they need to be reachable from outside.

Sources:
- MITRE ATT&CK T1110.001, Password Guessing. <https://attack.mitre.org/techniques/T1110/001/>
- MITRE ATT&CK T1110.003, Password Spraying. <https://attack.mitre.org/techniques/T1110/003/>
- OWASP, Brute Force Attack. <https://owasp.org/www-community/attacks/Brute_force_attack>
