# Networking Core Protocols

## Introduction

<div><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/ub40hEP5SUOjHypF_gvX_A/embed"></iframe></p><p>This room is the third room in a series of four rooms about computer networking:</p><ul><li><a href="#">Networking Concepts</a></li><li><a href="#">Networking Essentials</a></li><li>Networking Core Protocols (this room)</li><li><a href="#">Networking Secure Protocols</a></li></ul><h3><span>Room Prerequisites</span></h3><p>To benefit from this room, we recommend that you know the following:</p><ul><li>ISO OSI model and layers</li><li>TCP/IP model and layers</li><li>Ethernet, IP, and TCP protocols</li></ul><p>In other words, starting this room after <a href="#">Networking Concepts</a> is the recommended approach.</p><h3><span>Learning Objectives</span></h3><p>By the time you finish this room, you will have learned about the following protocols:</p><ul><li>WHOIS</li><li>DNS</li><li>HTTP and FTP</li><li>SMTP, POP3, and IMAP</li></ul><p>Click on the <strong>Start AttackBox</strong> button at the top; click on the <strong>Start Lab Machine</strong> button belowt to start the attached lab machine (VM).</p><p>Give them about 2-3 minutes to boot up. Once the two machines are ready, we need to start the terminal on the AttackBox to follow along starting with Task 4.</p></div>

## DNS: Remembering Addresses

<div><p>Do you remember the IP addresses of your favourite websites? Unless it is a private IP address of a local device, no one needs to worry about memorizing IP addresses. This is in part due to the Domain Name System (DNS), which is responsible for properly mapping a domain name to an IP address.</p><p>DNS operates at the Application Layer, i.e., Layer 7 of the ISO OSI model. DNS traffic uses UDP port 53 by default and TCP port 53 as a default fallback. There are many types of DNS records; however, in this task, we will focus on the following four:</p><ul><li><strong>A record</strong>: The A (Address) record maps a hostname to one or more IPv4 addresses. For example, you can set <code>example.com</code> to resolve to <code>172.17.2.172</code>.</li><li><strong>AAAA Record</strong>: The AAAA record is similar to the A Record, but it is for IPv6. Remember that it is AAAA (quad-A), as AA and AAA would refer to a battery size; furthermore, AAA refers to <em>Authentication, Authorization, and Accounting</em>; neither falls under DNS.</li><li><strong>CNAME Record</strong>: The CNAME (Canonical Name) record maps a domain name to another domain name. For example, <code>www.example.com</code> can be mapped to <code>example.com</code> or even to <code>example.org</code>.</li><li><strong>MX Record</strong>: The MX (Mail Exchange) record specifies the mail server responsible for handling emails for a domain.</li></ul><p>In other words, when you type <code>example.com</code> in your browser, your browser tries to resolve this domain name by querying the DNS server for the A record. However, when you try to send an email to <code>test@example.com</code>, the mail server would query the DNS server to find the MX record.</p><p>If you want to look up the IP address of a domain from the command line, you can use a tool such as <code>nslookup</code>. Consider the example in the terminal below where we look up <code>example.com</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash"><span class="token function">nslookup</span> www.example.com</span></span><span class="token output">Server:         127.0.0.53
Address:        127.0.0.53#53

Non-authoritative answer:
Name:   www.example.com
Address: 93.184.215.14
Name:   www.example.com
Address: 2606:2800:21f:cb07:6820:80da:af6b:8b2c</span></code></pre></div></div><p>The query above led to four packets. In the terminal below, we can see that the first and third packets send DNS queries for the A and AAAA records, respectively. The second and fourth packets show the DNS query responses.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">tshark <span class="token parameter variable">-r</span> dns-query.pcapng <span class="token parameter variable">-Nn</span></span></span><span class="token output">    1 0.000000000 192.168.66.89 → 192.168.66.1 DNS 86 Standard query 0x2e0f A www.example.com OPT
    2 0.059049584 192.168.66.1 → 192.168.66.89 DNS 102 Standard query response 0x2e0f A www.example.com A 93.184.215.14 OPT
    3 0.059721705 192.168.66.89 → 192.168.66.1 DNS 86 Standard query 0x96e1 AAAA www.example.com OPT
    4 0.101568276 192.168.66.1 → 192.168.66.89 DNS 114 Standard query response 0x96e1 AAAA www.example.com AAAA 2606:2800:21f:cb07:6820:80da:af6b:8b2c OPT</span></code></pre></div></div></div>

## WHOIS

<div><p>In the previous task, we covered how a domain name is resolved into an IP address. However, for this to happen, someone needs to have the authority to set the A, AAAA, and MX records, among other DNS records for the domain. Whoever registers a domain name is granted this power. Therefore, if you register example.com, you can set any valid DNS records for example.com.</p><p>You can register any available domain name for one or more years. You need to pay the annual fee, and you are required to provide <a href="https://www.icann.org/resources/pages/whois-data-accuracy-2017-06-20-en">accurate contact information</a> as the registrant. This information is part of the data available via WHOIS records and is available publicly. (Although written in uppercase, WHOIS is not an acronym; it is pronounced <em>who is</em>.) However, don’t worry if you want to register a domain without revealing your contact information publicly; you can use one of the privacy services that hide all your information from the WHOIS records.</p><p>You can look up the WHOIS records of any registered domain name using one of the online services or via the command-line tool <code>whois</code>, available on Linux systems, among others. As expected, a WHOIS record provides information about the entity that registered a domain name, including name, phone number, email, and address. In the screenshot shown below, you can see when the record was first created and when it was last updated. Moreover, you can find the registrant’s name, address, phone, and email.</p><p align="center"><img alt="Example WHOIS record" src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849535407.png"/><br/></p><p>In the terminal output below, we have used the <code>whois</code> command to look up a domain whose WHOIS record is protected by privacy protection.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">whois <span class="token punctuation">[</span>REDACTED<span class="token punctuation">]</span>.com</span></span><span class="token output">[...]
Domain Name: [REDACTED].COM
Registry Domain ID: [REDACTED]
Registrar WHOIS Server: whois.godaddy.com
Registrar URL: https://www.godaddy.com
Updated Date: 2017-07-05T16:02:43Z
Creation Date: 1993-04-02T00:00:00Z
Registrar Registration Expiration Date: 2026-10-20T14:56:17Z
Registrar: GoDaddy.com, LLC
Registrar IANA ID: 146
Registrar Abuse Contact Email: abuse@godaddy.com
Registrar Abuse Contact Phone: +1.4806242505
[...]
Registrant Name: Registration Private
Registrant Organization: Domains By Proxy, LLC
Registrant Street: DomainsByProxy.com
[...]</span></code></pre></div></div></div>

## HTTP(S): Accessing the Web

<div><p>When you fire up your browser, you mainly use HTTP and HTTPS protocols. HTTP stands for Hypertext Transfer Protocol; the S in HTTPS stands for Secure. This protocol relies on TCP and defines how your web browser communicates with the web servers.</p><p>Some of the commands or methods that your web browser commonly issues to the web server are:</p><ul><li><code>GET</code> retrieves data from a server, such as an HTML file or an image.</li><li><code>POST</code> allows us to submit new data to the server, such as submitting a form or uploading a file.</li><li><code>PUT</code> is used to create a new resource on the server and to update and overwrite existing information.</li><li><code>DELETE</code>, as the name suggests, is used to delete a specified file or resource on the server.</li></ul><p>HTTP and HTTPS commonly use TCP ports 80 and 443, respectively, and less commonly other ports such as 8080 and 8443.</p><p>In the following example, we use our Firefox browser to access the web server on <code>MACHINE_IP</code>. Our browser fetches the web page and displays it perfectly; however, we are interested in what happens behind the scenes.</p><p align="center"><img alt="Example website as displayed in a web browser." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849564795.png"/><br/></p><p>Using Wireshark, we can examine the exchange between the Firefox browser and the web server more closely. The screenshot below from Wireshark shows the text sent by our browser in <strong>red</strong> and the web server response in <strong>blue</strong>. As you can tell, a lot of information is exchanged between the client and the server that does not get rendered to the user. Examples include the web server version and when the page was last modified.</p><p align="center"><img alt="The data exchanged between the web browser and the web server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849586345.png"/><br/></p><p>As you remember from <a href="#">Networking Concepts</a>, we used the <code>telnet</code> client to connect to the web server running on <code>MACHINE_IP</code> at port <code>80</code>. We had to send a couple of lines: <code>GET / HTTP/1.1</code> and <code>Host: anything</code> to get the page we wanted. (On some servers, you might get the file without sending <code>Host: anything</code>.) You can use this method to access any page and not just the default page <code>/</code>. To get <code>file.html</code>, you would send <code>GET /file.html HTTP/1.1</code>, for instance (<code>GET /file.html</code> might work depending on the web server in use). This approach is efficient for troubleshooting as you would be “talking HTTP” with the server.</p></div>

## FTP: Transferring Files

<div><p>Unlike HTTP, which is designed to retrieve web pages, File Transfer Protocol (FTP) is designed to transfer files. As a result, FTP is very efficient for file transfer, and when all conditions are equal, it can achieve higher speeds than HTTP.</p><p>Example commands defined by the FTP protocol are:</p><ul><li><code>USER</code> is used to input the username</li><li><code>PASS</code> is used to enter the password</li><li><code>RETR</code> (retrieve) is used to download a file from the FTP server to the client.</li><li><code>STOR</code> (store) is used to upload a file from the client to the FTP server.</li></ul><p>FTP server listens on TCP port 21 by default; data transfer is conducted via another connection from the client to the server.</p><p>In the terminal below we executed the command <code>ftp MACHINE_IP</code> to connect to the remote FTP server using the local <code>ftp</code> client. Then we went through the following steps:</p><ul><li>We used the username <code>anonymous</code> to log in</li><li>We didn’t need to provide any password</li><li>Issuing <code>ls</code> returned a list of files available for download</li><li><code>type ascii</code> switched to ASCII mode as this is a text file</li><li><code>get coffee.txt</code> allowed us to retrieve the file we want</li></ul><p>The command exchange via the FTP client is shown in the terminal below.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash"><span class="token function">ftp</span> MACHINE_IP</span></span><span class="token output">Connected to MACHINE_IP (MACHINE_IP).
220 (vsFTPd 3.0.5)
Name (MACHINE_IP:strategos): anonymous
331 Please specify the password.
Password:
230 Login successful.
Remote system type is UNIX.
Using binary mode to transfer files.
ftp&gt; ls
227 Entering Passive Mode (10,10,41,192,134,10).
150 Here comes the directory listing.
-rw-r--r--    1 0        0            1480 Jun 27 08:03 coffee.txt
-rw-r--r--    1 0        0              14 Jun 27 08:04 flag.txt
-rw-r--r--    1 0        0            1595 Jun 27 08:05 tea.txt
226 Directory send OK.
ftp&gt; type ascii
200 Switching to ASCII mode.
ftp&gt; get coffee.txt
local: coffee.txt remote: coffee.txt
227 Entering Passive Mode (10,10,41,192,57,100).
150 Opening BINARY mode data connection for coffee.txt (1480 bytes).
WARNING! 47 bare linefeeds received in ASCII mode
File may not have transferred correctly.
226 Transfer complete.
1480 bytes received in 8e-05 secs (18500.00 Kbytes/sec)
ftp&gt; quit
221 Goodbye.</span></code></pre></div></div><p>We used Wireshark to examine the exchanged messages more closely. The client’s messages are in <strong>red</strong>, while the server’s responses are in <strong>blue</strong>. Notice how various commands differ between the client and the server. For example, when you type <code>ls</code> on the client, the client sends <code>LIST</code> to the server. One last thing to note is that the directory listing and the file we downloaded are sent over a separate connection each.</p><p align="center"><img alt="The data exchanged between the FTP client and the FTP server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849609513.png"/></p></div>

## SMTP: Sending Email

<div><p>As with browsing the web and downloading files, sending email needs its own protocol. Simple Mail Transfer Protocol (SMTP) defines how a mail client talks with a mail server and how a mail server talks with another.</p><p>The analogy for the SMTP protocol is when you go to the local post office to send a package. You greet the employee, tell them where you want to send your package, and provide the sender’s information before handing them the package. Depending on the country you are in, you might be asked to show your identity card. This process is not very different from an SMTP session.</p><p>Let’s present some of the commands used by your mail client when it transfers an email to an SMTP server:</p><ul><li><code>HELO</code> or <code>EHLO</code> initiates an SMTP session</li><li><code>MAIL FROM</code> specifies the sender’s email address</li><li><code>RCPT TO</code> specifies the recipient’s email address</li><li><code>DATA</code> indicates that the client will begin sending the content of the email message</li><li><code>.</code> is sent on a line by itself to indicate the end of the email message<br/></li></ul><p>The terminal below shows an example of an email sent via <code>telnet</code>. The SMTP server listens on TCP port 25 by default.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">telnet MACHINE_IP <span class="token number">25</span></span></span><span class="token output">Trying MACHINE_IP...
Connected to MACHINE_IP.
Escape character is '^]'.
220 example.local ESMTP Exim 4.95 Ubuntu Thu, 27 Jun 2024 16:18:09 +0000
HELO client.local
250 example.local Hello client.local [10.11.81.126]
MAIL FROM: &lt;user@client.local&gt;
250 OK
RCPT TO: &lt;strategos@server.local&gt;
250 Accepted
DATA
354 Enter message, ending with "." on a line by itself
From: user@client.local
To: strategos@server.local
Subject: Telnet email

Hello. I am using telnet to send you an email!
.
250 OK id=1sMrpq-0001Ah-UT
QUIT
221 example.local closing connection
Connection closed by foreign host.</span></code></pre></div></div><p>Obviously, sending an email using <code>telnet</code> is quite cumbersome; however, it helps you better understand the commands that your email client issues under the hood. The Wireshark capture shows the exchange in colours; the client’s messages are in red, while the server’s responses are in blue.</p><p align="center"><img alt="The data exchanged between the client and the SMTP server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849634602.png"/><br/></p><p>Now that we have covered some basic HTTP, FTP, and SMTP commands, you should have gained a solid understanding of how protocols are designed and used. It should be effortless to learn how other text-based protocols, such as POP3 and IMAP, work.</p></div>

## POP3: Receiving Email

<div><p>You’ve received an email and want to download it to your local mail client. The Post Office Protocol version 3 (POP3) is designed to allow the client to communicate with a mail server and retrieve email messages.</p><p>Without going into in-depth technical details, an email client sends its messages by relying on SMTP and retrieves them using POP3. SMTP is similar to handing your envelope or package to the post office, and POP3 is similar to checking your local mailbox for new letters or packages.</p><p align="center"><img alt="POP3 is like a personal mailbox. SMTP is like the Post Office designated box." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1726733700701.svg"/><br/></p><p>Some common POP3 commands are:</p><ul><li><code>USER &lt;username&gt;</code> identifies the user</li><li><code>PASS &lt;password&gt;</code> provides the user’s password</li><li><code>STAT</code> requests the number of messages and total size</li><li><code>LIST</code> lists all messages and their sizes</li><li><code>RETR &lt;message_number&gt;</code> retrieves the specified message</li><li><code>DELE &lt;message_number&gt;</code> marks a message for deletion</li><li><code>QUIT</code> ends the POP3 session applying changes, such as deletions</li></ul><p>In the terminal below, we can see a POP3 session over telnet. Since the POP3 server listens on TCP port 110 by default, the command to connect to the TELNET port is <code>telnet MACHINE_IP 110</code>. The exchange below retrieves the email message sent in the previous task.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">telnet MACHINE_IP <span class="token number">110</span></span></span><span class="token output">Trying MACHINE_IP...
Connected to MACHINE_IP.
Escape character is '^]'.
+OK [XCLIENT] Dovecot (Ubuntu) ready.
AUTH
+OK
PLAIN
.
USER strategos
+OK
PASS 
+OK Logged in.
STAT
+OK 3 1264
LIST
+OK 3 messages:
1 407
2 412
3 445
.
RETR 3
+OK 445 octets
Return-path: &lt;user@client.local&gt;
Envelope-to: strategos@server.local
Delivery-date: Thu, 27 Jun 2024 16:19:35 +0000
Received: from [10.11.81.126] (helo=client.local)
        by example.local with smtp (Exim 4.95)
        (envelope-from &lt;user@client.local&gt;)
        id 1sMrpq-0001Ah-UT
        for strategos@server.local;
        Thu, 27 Jun 2024 16:19:35 +0000
From: user@client.local
To: strategos@server.local
Subject: Telnet email

Hello. I am using telnet to send you an email!
.
QUIT
+OK Logging out.
Connection closed by foreign host.</span></code></pre></div></div><p>Someone capturing the network packets would be able to intercept the exchanged traffic. As per previous Wireshark captures, the commands in red are sent by the client, and the lines in blue are the server’s. It is also clear that someone capturing the traffic can read the passwords.</p><p align="center"><img alt="The data exchanged between the client and the POP3 server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849655900.png"/><br/></p><p>Connecting to a POP3 server requires authentication. Use the following login credentials when needed:</p><ul><li>Username: <code>linda</code></li><li>Password: <code>Pa$$123</code></li></ul></div>

## IMAP: Synchronizing Email

<div><p>POP3 is enough when working from one device, e.g., your favourite email client on your desktop computer. However, what if you want to check your email from your office desktop computer and from your laptop or smartphone? In this scenario, you need a protocol that allows synchronization of messages instead of deleting a message after retrieving it. One solution to maintaining a synchronized mailbox across multiple devices is Internet Message Access Protocol (IMAP).</p><p>IMAP allows synchronizing read, moved, and deleted messages. IMAP is quite convenient when you check your email via multiple clients. Unlike POP3, which tends to minimize server storage as email is downloaded and deleted from the remote server, IMAP tends to use more storage as email is kept on the server and synchronized across the email clients.</p><p>The IMAP protocol commands are more complicated than the POP3 protocol commands. We list a few examples below:</p><ul><li><code>LOGIN &lt;username&gt; &lt;password&gt;</code> authenticates the user</li><li><code>SELECT &lt;mailbox&gt;</code> selects the mailbox folder to work with</li><li><code>FETCH &lt;mail_number&gt; &lt;data_item_name&gt;</code> Example <code>fetch 3 body[]</code> to fetch message number 3, header and body.</li><li><code>MOVE &lt;sequence_set&gt; &lt;mailbox&gt;</code> moves the specified messages to another mailbox</li><li><code>COPY &lt;sequence_set&gt; &lt;data_item_name&gt;</code> copies the specified messages to another mailbox</li><li><code>LOGOUT</code> logs out</li></ul><p>Knowing that the IMAP server listens on TCP port 143 by default, we will use <code>telnet</code> to connect to <code>MACHINE_IP</code>’s port 143 and fetch the message we sent in an earlier task.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">telnet <span class="token number">10.10</span>.41.192 <span class="token number">143</span></span></span><span class="token output">Trying 10.10.41.192...
Connected to 10.10.41.192.
Escape character is '^]'.
* OK [CAPABILITY IMAP4rev1 SASL-IR LOGIN-REFERRALS ID ENABLE IDLE LITERAL+ STARTTLS AUTH=PLAIN] Dovecot (Ubuntu) ready.
A LOGIN strategos
A OK [CAPABILITY IMAP4rev1 SASL-IR LOGIN-REFERRALS ID ENABLE IDLE SORT SORT=DISPLAY THREAD=REFERENCES THREAD=REFS THREAD=ORDEREDSUBJECT MULTIAPPEND URL-PARTIAL CATENATE UNSELECT CHILDREN NAMESPACE UIDPLUS LIST-EXTENDED I18NLEVEL=1 CONDSTORE QRESYNC ESEARCH ESORT SEARCHRES WITHIN CONTEXT=SEARCH LIST-STATUS BINARY MOVE SNIPPET=FUZZY PREVIEW=FUZZY PREVIEW STATUS=SIZE SAVEDATE LITERAL+ NOTIFY SPECIAL-USE] Logged in
B SELECT inbox
* FLAGS (\Answered \Flagged \Deleted \Seen \Draft)
* OK [PERMANENTFLAGS (\Answered \Flagged \Deleted \Seen \Draft \*)] Flags permitted.
* 4 EXISTS
* 0 RECENT
* OK [UNSEEN 2] First unseen.
* OK [UIDVALIDITY 1719824692] UIDs valid
* OK [UIDNEXT 5] Predicted next UID
B OK [READ-WRITE] Select completed (0.001 + 0.000 secs).
C FETCH 3 body[]
* 3 FETCH (BODY[] {445}
Return-path: &lt;user@client.local&gt;
Envelope-to: strategos@server.local
Delivery-date: Thu, 27 Jun 2024 16:19:35 +0000
Received: from [10.11.81.126] (helo=client.local)
        by example.local with smtp (Exim 4.95)
        (envelope-from &lt;user@client.local&gt;)
        id 1sMrpq-0001Ah-UT
        for strategos@server.local;
        Thu, 27 Jun 2024 16:19:35 +0000
From: user@client.local
To: strategos@server.local
Subject: Telnet email

Hello. I am using telnet to send you an email!
)
C OK Fetch completed (0.001 + 0.000 secs).
D LOGOUT
* BYE Logging out
D OK Logout completed (0.001 + 0.000 secs).
Connection closed by foreign host.</span></code></pre></div></div><p>The screenshot below shows the exchanged messages between the client and the server as seen from Wireshark. The client only needed to send four commands, shown in red, and the “long” server responses are shown in blue.</p><p align="center"><img alt="The data exchanged between the client and the IMAP server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849677604.png"/><br/></p></div>

## Conclusion

<div><p>In the previous room, we discussed the TELNET protocol; this room focused on other fundamental protocols: DNS, HTTP, FTP, SMTP, POP3, and IMAP. With the protocols covered, we now have a better understanding of how domain names are resolved, how web pages are served, and how email is sent and received. Another primary purpose of this room is to give you a good understanding of how a protocol functions behind the graphical interfaces.</p><p>The table below summarizes the default port numbers of the protocols we have covered so far.</p><div class="table-scroll-wrapper"><table class="table table-bordered"><thead><tr><th><strong>Protocol</strong></th><th><strong>Transport Protocol</strong></th><th><strong>Default Port Number</strong></th></tr></thead><tbody><tr><td>TELNET</td><td>TCP</td><td>23</td></tr><tr><td>DNS</td><td>UDP or TCP</td><td>53</td></tr><tr><td>HTTP</td><td>TCP</td><td>80</td></tr><tr><td>HTTPS</td><td>TCP</td><td>443</td></tr><tr><td>FTP</td><td>TCP</td><td>21</td></tr><tr><td>SMTP</td><td>TCP</td><td>25</td></tr><tr><td>POP3</td><td>TCP</td><td>110</td></tr><tr><td>IMAP</td><td>TCP</td><td>143</td></tr></tbody></table></div></div>
