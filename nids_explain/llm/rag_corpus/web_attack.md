# WEB_ATTACK: attacks on web applications

## Definition

Web-based attacks target web services. In CICIoT2023 they target the web services that run on IoT devices. Exploiting a weakness in an Internet-facing application can give an attacker initial access to a network.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- MITRE ATT&CK T1190, Exploit Public-Facing Application. <https://attack.mitre.org/techniques/T1190/>

## Web attacks in the CICIoT2023 dataset

This system groups five CICIoT2023 labels under WEB_ATTACK: SQL injection, command injection, backdoor malware, uploading attack and cross-site scripting (XSS).

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## SQL injection

The attacker inserts SQL code into the input of an application so that the database runs it. A successful attack can read or change data, run administrative operations on the database and, in some cases, issue commands to the operating system.

Sources:
- OWASP, SQL Injection. <https://owasp.org/www-community/attacks/SQL_Injection>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Command injection

The attacker makes a vulnerable application run commands on the host operating system. It is possible when the application passes unsafe user input, such as forms, cookies or HTTP headers, to a system shell. The commands usually run with the privileges of the application.

Sources:
- OWASP, Command Injection. <https://owasp.org/www-community/attacks/Command_Injection>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Cross-site scripting (XSS)

The attacker injects a malicious script into a trusted web page, and the browser of another user runs it. The script can read cookies, session tokens and other sensitive information that the browser keeps for that site.

Sources:
- OWASP, Cross Site Scripting (XSS). <https://owasp.org/www-community/attacks/xss/>
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Uploading attack and backdoor malware

An uploading attack abuses the file upload function of an application to place a malicious file on the server. The file can be a web shell, a script that gives the attacker a way to run commands on the server. Backdoor malware creates a hidden entry point that allows access at a later time.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>
- OWASP, Unrestricted File Upload. <https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload>
- MITRE ATT&CK T1505.003, Web Shell. <https://attack.mitre.org/techniques/T1505/003/>

## Limits of flow features

The model receives flow features such as packet lengths, rates and TCP flags, not the content of the HTTP requests. A WEB_ATTACK prediction therefore cannot show which injection or file was used. Confirming it requires the web server logs or the captured packets.

Sources:
- Neto et al., CICIoT2023, Sensors 23(13), 5941, 2023. <https://doi.org/10.3390/s23135941>

## Response

Review the web server logs and recently uploaded files. SQL injection is prevented with parameterized queries, command injection depends largely on insufficient input validation, and uploads need checks on the file name, path, size and content.

Sources:
- OWASP, SQL Injection. <https://owasp.org/www-community/attacks/SQL_Injection>
- OWASP, Command Injection. <https://owasp.org/www-community/attacks/Command_Injection>
- OWASP, Unrestricted File Upload. <https://owasp.org/www-community/vulnerabilities/Unrestricted_File_Upload>
