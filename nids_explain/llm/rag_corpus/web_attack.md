# WEB_ATTACK: attacks on web applications

## Definition

Web-based attacks target web services in several ways, including injection, hijacking and poisoning. In CICIoT2023 they target the web services that run on IoT devices. The attacker exploits a weakness in a system that is reachable from the Internet, which can be a software bug, a temporary glitch or a misconfiguration. A successful attack can give initial access to a network. Devices at the edge of the network are also targeted, because many of them lack strong defenses of their own.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1190, Exploit Public-Facing Application. <https://attack.mitre.org/techniques/T1190/>

## Web attacks in the CICIoT2023 dataset

This system groups five CICIoT2023 labels under WEB_ATTACK: SQL injection, command injection, backdoor malware, uploading attack and cross-site scripting (XSS). The authors of the dataset also list browser hijacking as a web-based attack, but this system places it under BRUTE_FORCE. The five types differ in method: the injections and XSS insert malicious input, the uploading attack places a file on the server, and backdoor malware keeps access for later.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## SQL injection

The attacker inserts SQL code into the input fields of an application, so that the database runs it. This is possible when data from an untrusted source is used to build an SQL query dynamically. A successful attack can read sensitive data, insert, change or delete records, and run administrative operations such as shutting down the database. In some cases it can issue commands to the operating system. If the login check uses a vulnerable query, the attacker may be able to log in as another user without knowing the password.

Sources:
- OWASP, SQL Injection. <https://owasp.org/www-community/attacks/SQL_Injection>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Command injection

The attacker makes a vulnerable application run arbitrary commands on the host operating system. It is possible when the application passes unsafe user input, such as forms, cookies or HTTP headers, to a system shell. The commands usually run with the privileges of the vulnerable application. The main cause is insufficient input validation. Command injection differs from code injection: the attacker does not add new code to the application but extends the system commands that the application already executes.

Sources:
- OWASP, Command Injection. <https://owasp.org/www-community/attacks/Command_Injection>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Cross-site scripting (XSS)

The attacker injects a malicious script into a trusted web page, and the browser of another user runs it. This is possible when an application includes user input in its output without validating or encoding it. The browser cannot know that the script should not be trusted, so the script can read cookies, session tokens and other sensitive information kept for that site. It can also change the content of the page or redirect the user to a site controlled by the attacker. The victim is the user of the site.

Sources:
- OWASP, Cross Site Scripting (XSS). <https://owasp.org/www-community/attacks/xss/>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Uploading attack and backdoor malware

An uploading attack abuses the file upload function of an application to place a malicious file on the server. The consequences range from defacement to complete takeover of the system. The file can be a web shell, a script that gives the attacker a way to run commands on the server and to use it as a gateway into the network. Backdoor malware creates a hidden entry point that bypasses security measures and allows access at a later time.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- OWASP, Unrestricted File Upload. <https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload>
- MITRE ATT&CK T1505.003, Web Shell. <https://attack.mitre.org/techniques/T1505/003/>

## Related flow features

Definitions from the feature table of the dataset paper: Tot size is the length of the packet, and Min, Max, AVG, Std and Variance describe packet lengths in the flow. Header_Length is the header length. flow_duration is the duration of the flow, Number is its number of packets, and IAT is the time difference with the previous packet. ack_count and urg_count are the numbers of packets with that flag set. These features describe the size and timing of the exchange with the web service. Normal browsing is described by the same features, so they are weak evidence on their own.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Limits of flow features

The model receives numerical features, such as packet lengths, rates and TCP flags, calculated over a group of packets. It does not receive the content of the HTTP requests. A WEB_ATTACK prediction therefore cannot show which input, command, script or file was used, or which of the five attack types took place. It also does not show whether the attack succeeded. Confirming it requires the web server logs or the captured packets.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Response

Review the web server logs for unusual input in forms, cookies and headers, and check recently uploaded files for scripts and web shells. SQL injection is prevented with parameterized queries. Command injection is largely the result of insufficient input validation, so validate all input that reaches a system command. XSS is prevented by validating input and encoding output. Uploads need checks on the file name, path, size and content. Limiting the privileges of the application reduces the damage of a successful attack.

Sources:
- OWASP, SQL Injection. <https://owasp.org/www-community/attacks/SQL_Injection>
- OWASP, Command Injection. <https://owasp.org/www-community/attacks/Command_Injection>
- OWASP, Cross Site Scripting (XSS). <https://owasp.org/www-community/attacks/xss/>
- OWASP, Unrestricted File Upload. <https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload>
