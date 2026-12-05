# নেটওয়ার্কিং কোর Protocols

## ভূমিকা

<div><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/ub40hEP5SUOjHypF_gvX_A/embed"></iframe></p><p>এই কক্ষটি কম্পিউটার নেটওয়ার্কিং সম্পর্কে চারটি কক্ষের সিরিজের তৃতীয় কক্ষ:</p><ul><li><a href="#">নেটওয়ার্কিং ধারণা</a></li><li><a href="#">নেটওয়ার্কিং অপরিহার্য</a></li><li>নেটওয়ার্কিং কোর Protocols (এই রুম)</li><li><a href="#">নেটওয়ার্কিং নিরাপদ Protocols</a></li></ul><h3><span>রুম পূর্বশর্ত</span></h3><p>এই রুম থেকে উপকৃত হওয়ার জন্য, আমরা আপনাকে নিম্নলিখিতগুলি জানার পরামর্শ দিই:</p><ul><li>ISO OSI মডেল এবং স্তরগুলি</li><li>TCP/IP মডেল এবং স্তরগুলি</li><li>Ethernet, IP, এবং TCP protocols</li></ul><p>অন্য কথায়, এই রুম পরে শুরু <a href="#">নেটওয়ার্কিং ধারণা</a> প্রস্তাবিত পদ্ধতি।</p><h3><span>শেখার উদ্দেশ্য</span></h3><p>আপনি এই রুমটি শেষ করার সময়, আপনি নিম্নলিখিত protocols সম্পর্কে জানতে পারবেন:</p><ul><li>WHOIS</li><li>DNS</li><li>HTTP এবং FTP</li><li>SMTP, POP3, এবং IMAP</li></ul><p>এ ক্লিক করুন <strong>AttackBox শুরু করুন</strong> শীর্ষে button; এ ক্লিক করুন <strong>ল্যাব মেশিন চালু করুন</strong> সংযুক্ত ল্যাব মেশিন চালু করতে button belowt (VM)।</p><p>তাদের বুট আপ করতে প্রায় 2-3 মিনিট সময় দিন। দুটি মেশিন প্রস্তুত হয়ে গেলে, টাস্ক 4 এর সাথে শুরু করার জন্য আমাদের AttackBox-এ terminal চালু করতে হবে।</p></div>

## DNS: ঠিকানা মনে রাখা

<div><p>আপনি কি আপনার প্রিয় ওয়েবসাইটগুলির IP ঠিকানাগুলি মনে রাখবেন? এটি একটি স্থানীয় ডিভাইসের একটি ব্যক্তিগত IP address না হলে, IP ঠিকানাগুলি মনে রাখার বিষয়ে কারও চিন্তা করার দরকার নেই৷ এটি আংশিকভাবে Domain Name System (DNS) এর কারণে হয়েছে, যা একটি domain নামকে একটি IP address-এ সঠিকভাবে ম্যাপ করার জন্য দায়ী৷</p><p>DNS Application লেয়ারে কাজ করে, অর্থাৎ, ISO OSI মডেলের লেয়ার 7। DNS ট্রাফিক default দ্বারা UDP port 53 এবং TCP port 53 একটি default ফলস হিসাবে ব্যবহার করে। DNS records অনেক ধরনের আছে; যাইহোক, এই কাজটিতে, আমরা নিম্নলিখিত চারটির উপর ফোকাস করব:</p><ul><li><strong>একটি record</strong>: A (ঠিকানা) record একটি hostname এক বা একাধিক IPv4 ঠিকানায় ম্যাপ করে। উদাহরণস্বরূপ, আপনি সেট করতে পারেন <code>example.com</code> সমাধান করতে <code>172.17.2.172</code>.</li><li><strong>AAAA Record</strong>: AAAA record A Record এর মতো, কিন্তু এটি IPv6 এর জন্য। মনে রাখবেন যে এটি AAAA (quad-A), কারণ AA এবং AAA একটি ব্যাটারির আকারকে নির্দেশ করবে; উপরন্তু, AAA বোঝায় <em>Authentication, Authorization, এবং অ্যাকাউন্টিং</em>; উভয়ই DNS এর অধীনে পড়ে না।</li><li><strong>CNAME Record</strong>: CNAME (ক্যাননিকাল নাম) record একটি domain নাম অন্য domain নামের সাথে মানচিত্র করে। যেমন, <code>www.example.com</code> ম্যাপ করা যেতে পারে <code>example.com</code> অথবা এমনকি <code>example.org</code>.</li><li><strong>MX Record</strong>: MX (মেল এক্সচেঞ্জ) record একটি domain-এর ইমেলগুলি পরিচালনার জন্য দায়ী server মেলটিকে নির্দিষ্ট করে৷</li></ul><p>অন্য কথায়, আপনি যখন টাইপ করেন <code>example.com</code> আপনার browser-এ, আপনার browser A record-এর জন্য DNS server জিজ্ঞাসা করে এই domain নামের সমাধান করার চেষ্টা করে। যাইহোক, যখন আপনি একটি email পাঠাতে চেষ্টা করুন <code>test@example.com</code>, server মেইলটি query এবং DNS server MX record খুঁজে পাবে।</p><p>আপনি যদি command line থেকে একটি domain এর IP address দেখতে চান, আপনি একটি টুল ব্যবহার করতে পারেন যেমন <code>nslookup</code>. নীচের terminal-এর উদাহরণটি বিবেচনা করুন যেখানে আমরা খুঁজছি <code>example.com</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash"><span class="token function">nslookup</span> www.example.com</span></span><span class="token output">Server:         127.0.0.53
Address:        127.0.0.53#53

Non-authoritative answer:
Name:   www.example.com
Address: 93.184.215.14
Name:   www.example.com
Address: 2606:2800:21f:cb07:6820:80da:af6b:8b2c</span></code></pre></div></div><p>উপরের query চারটি packets তে নেতৃত্ব দিয়েছে। নীচের terminal-এ, আমরা দেখতে পাচ্ছি যে প্রথম এবং তৃতীয় packets যথাক্রমে A এবং AAAA records-এর জন্য DNS queries পাঠায়। দ্বিতীয় এবং চতুর্থ packets DNS query প্রতিক্রিয়াগুলি দেখায়৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">tshark <span class="token parameter variable">-r</span> dns-query.pcapng <span class="token parameter variable">-Nn</span></span></span><span class="token output">    1 0.000000000 192.168.66.89 → 192.168.66.1 DNS 86 Standard query 0x2e0f A www.example.com OPT
    2 0.059049584 192.168.66.1 → 192.168.66.89 DNS 102 Standard query response 0x2e0f A www.example.com A 93.184.215.14 OPT
    3 0.059721705 192.168.66.89 → 192.168.66.1 DNS 86 Standard query 0x96e1 AAAA www.example.com OPT
    4 0.101568276 192.168.66.1 → 192.168.66.89 DNS 114 Standard query response 0x96e1 AAAA www.example.com AAAA 2606:2800:21f:cb07:6820:80da:af6b:8b2c OPT</span></code></pre></div></div></div>

## WHOIS

<div><p>আগের টাস্কে, আমরা কভার করেছি কিভাবে ক domain নাম একটি মধ্যে সমাধান করা হয় IP address. যাইহোক, এটি ঘটার জন্য, কাউকে A সেট করার কর্তৃত্ব থাকতে হবে, AAAA, এবং MX records, অন্যান্য মধ্যে DNS records জন্য domain. যে কেউ একটি নিবন্ধন domain নাম এই ক্ষমতা দেওয়া হয়. অতএব, আপনি যদি নিবন্ধন করেন example.com, আপনি কোন বৈধ সেট করতে পারেন DNS records জন্য example.com.</p><p>আপনি এক বা একাধিক বছরের জন্য উপলব্ধ domain নাম নিবন্ধন করতে পারেন। আপনাকে বার্ষিক ফি দিতে হবে, এবং আপনাকে প্রদান করতে হবে <a href="https://www.icann.org/resources/pages/whois-data-accuracy-2017-06-20-en">সঠিক যোগাযোগের তথ্য</a> নিবন্ধনকারী হিসাবে। এই তথ্যটি WHOIS records এর মাধ্যমে উপলব্ধ ডেটার অংশ এবং সর্বজনীনভাবে উপলব্ধ। (যদিও বড় হাতের অক্ষরে লেখা, WHOIS একটি সংক্ষিপ্ত রূপ নয়; এটি উচ্চারিত হয় <em>কে</em>.) যাইহোক, আপনি যদি আপনার যোগাযোগের তথ্য সর্বজনীনভাবে প্রকাশ না করে একটি domain নিবন্ধন করতে চান তবে চিন্তা করবেন না; আপনি services গোপনীয়তার একটি ব্যবহার করতে পারেন যা WHOIS records থেকে আপনার সমস্ত তথ্য লুকিয়ে রাখে।</p><p>আপনি অনলাইন services বা command-line টুলের মাধ্যমে যেকোনো একটি নিবন্ধিত domain নামের WHOIS records দেখতে পারেন <code>whois</code>, অন্যদের মধ্যে Linux সিস্টেমে উপলব্ধ। প্রত্যাশিত হিসাবে, একটি WHOIS record নাম, ফোন নম্বর, email, এবং ঠিকানা সহ একটি domain নাম নিবন্ধিত সত্তা সম্পর্কে তথ্য প্রদান করে৷ নীচে দেখানো স্ক্রিনশটটিতে, আপনি দেখতে পারেন কখন record প্রথম তৈরি করা হয়েছিল এবং কখন এটি সর্বশেষ আপডেট হয়েছিল৷ তাছাড়া, আপনি নিবন্ধনকারীর নাম, ঠিকানা, ফোন এবং email খুঁজে পেতে পারেন।</p><p align="center"><img alt="Example WHOIS record" src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849535407.png"/><br/></p><p>নীচের terminal output-এ, আমরা ব্যবহার করেছি <code>whois</code> command একটি domain সন্ধান করতে যার WHOIS record গোপনীয়তা সুরক্ষা দ্বারা সুরক্ষিত৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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

## HTTP(S): ওয়েব অ্যাক্সেস করা

<div><p>আপনি যখন আপনার browser ফায়ার করেন, আপনি প্রধানত HTTP এবং HTTPS protocols ব্যবহার করেন। HTTP মানে Hypertext Transfer Protocol; HTTPS-এ S-এর পূর্ণরূপ সিকিউর। এই protocol TCP এর উপর নির্ভর করে এবং আপনার web browser ওয়েব servers এর সাথে কীভাবে যোগাযোগ করে তা সংজ্ঞায়িত করে৷</p><p>কিছু commands বা পদ্ধতি যা আপনার web browser সাধারণত web server এ সমস্যা করে:</p><ul><li><code>GET</code> একটি server থেকে ডেটা পুনরুদ্ধার করে, যেমন একটি HTML file বা একটি চিত্র।</li><li><code>POST</code> আমাদের server এ নতুন ডেটা জমা দেওয়ার অনুমতি দেয়, যেমন একটি ফর্ম জমা দেওয়া বা একটি file আপলোড করা৷</li><li><code>PUT</code> server এবং update-এ একটি নতুন সংস্থান তৈরি করতে এবং বিদ্যমান তথ্য ওভাররাইট করতে ব্যবহৃত হয়।</li><li><code>DELETE</code>, নাম অনুসারে, server-এ একটি নির্দিষ্ট file বা সংস্থান মুছে ফেলতে ব্যবহৃত হয়।</li></ul><p>HTTP এবং HTTPS সাধারণত TCP ports 80 এবং 443 ব্যবহার করে, এবং কম সাধারণভাবে অন্যান্য ports যেমন 8080 এবং 8443 ব্যবহার করে।</p><p>নিম্নলিখিত উদাহরণে, আমরা web server অ্যাক্সেস করতে আমাদের Firefox browser ব্যবহার করি <code>MACHINE_IP</code>. আমাদের browser ওয়েব পৃষ্ঠা নিয়ে আসে এবং এটি পুরোপুরি প্রদর্শন করে; যাইহোক, আমরা পর্দার আড়ালে কি ঘটতে আগ্রহী.</p><p align="center"><img alt="Example website as displayed in a web browser." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849564795.png"/><br/></p><p>Wireshark ব্যবহার করে, আমরা Firefox browser এবং web server এর মধ্যে বিনিময় আরও ঘনিষ্ঠভাবে পরীক্ষা করতে পারি। Wireshark থেকে নীচের স্ক্রিনশটটি আমাদের browser দ্বারা পাঠানো পাঠ্য দেখায় <strong>লাল</strong> এবং web server response ইন <strong>নীল</strong>. আপনি বলতে পারেন, client এবং server-এর মধ্যে অনেক তথ্য আদান-প্রদান হয় যা user-এ রেন্ডার করা হয় না। উদাহরণগুলির মধ্যে রয়েছে web server সংস্করণ এবং পৃষ্ঠাটি শেষবার কখন পরিবর্তন করা হয়েছিল৷</p><p align="center"><img alt="The data exchanged between the web browser and the web server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849586345.png"/><br/></p><p>আপনি থেকে মনে আছে <a href="#">নেটওয়ার্কিং ধারণা</a>, আমরা ব্যবহার করেছি <code>telnet</code> client চালু হচ্ছে web server এর সাথে সংযোগ করতে <code>MACHINE_IP</code> port এ <code>80</code>. আমাদের কয়েকটি লাইন পাঠাতে হয়েছিল: <code>GET / HTTP/1.1</code> এবং <code>Host: anything</code> আমরা চেয়েছিলাম পেজ পেতে. (কিছু servers এ, আপনি না পাঠিয়েই file পেতে পারেন <code>Host: anything</code>.) আপনি শুধুমাত্র default পৃষ্ঠা নয়, যেকোনো পৃষ্ঠা অ্যাক্সেস করতে এই পদ্ধতিটি ব্যবহার করতে পারেন <code>/</code>. পেতে <code>file.html</code>, আপনি পাঠাতে হবে <code>GET /file.html HTTP/1.1</code>, উদাহরণস্বরূপ (<code>GET /file.html</code> ব্যবহার করা web server এর উপর নির্ভর করে কাজ করতে পারে)। এই পদ্ধতিটি সমস্যা সমাধানের জন্য কার্যকর কারণ আপনি server এর সাথে "HTTP কথা বলছেন"৷</p></div>

## FTP: Files স্থানান্তর করা হচ্ছে

<div><p>HTTP এর বিপরীতে, যা ওয়েব পৃষ্ঠাগুলি পুনরুদ্ধার করার জন্য ডিজাইন করা হয়েছে, File স্থানান্তর Protocol (FTP) files স্থানান্তর করার জন্য ডিজাইন করা হয়েছে৷ ফলস্বরূপ, FTP file স্থানান্তরের জন্য অত্যন্ত দক্ষ, এবং যখন সমস্ত শর্ত সমান হয়, তখন এটি HTTP এর চেয়ে বেশি গতি অর্জন করতে পারে।</p><p>commands FTP protocol দ্বারা সংজ্ঞায়িত উদাহরণ হল:</p><ul><li><code>USER</code> input username ব্যবহার করা হয়</li><li><code>PASS</code> password প্রবেশ করতে ব্যবহৃত হয়</li><li><code>RETR</code> (পুনরুদ্ধার) download এবং FTP server থেকে client-এ file ব্যবহার করা হয়।</li><li><code>STOR</code> (স্টোর) upload একটি file থেকে client থেকে FTP server-এ ব্যবহৃত হয়।</li></ul><p>FTP server default দ্বারা TCP port 21 শুনছে; ডেটা স্থানান্তর client থেকে server-এ অন্য সংযোগের মাধ্যমে পরিচালিত হয়।</p><p>নীচে terminal-এ আমরা command কার্যকর করেছি <code>ftp MACHINE_IP</code> স্থানীয় ব্যবহার করে দূরবর্তী FTP server এর সাথে সংযোগ করতে <code>ftp</code> client. তারপরে আমরা নিম্নলিখিত ধাপগুলি অতিক্রম করেছি:</p><ul><li>আমরা username ব্যবহার করেছি <code>anonymous</code> log in থেকে</li><li>আমাদের কোনো password প্রদান করতে হবে না</li><li>ইস্যু করছে <code>ls</code> download এর জন্য উপলব্ধ files এর একটি তালিকা ফেরত দিয়েছে</li><li><code>type ascii</code> ASCII মোডে স্যুইচ করা হয়েছে কারণ এটি একটি পাঠ্য file</li><li><code>get coffee.txt</code> আমরা যে file চাই তা পুনরুদ্ধার করার অনুমতি দিয়েছে</li></ul><p>command FTP client এর মাধ্যমে নিচের terminal-এ দেখানো হয়েছে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
221 Goodbye.</span></code></pre></div></div><p>বিনিময় করা বার্তাগুলিকে আরও ঘনিষ্ঠভাবে পরীক্ষা করতে আমরা Wireshark ব্যবহার করেছি৷ client-এর মেসেজ আছে <strong>লাল</strong>, যখন server এর প্রতিক্রিয়া আছে <strong>নীল</strong>. লক্ষ্য করুন কিভাবে বিভিন্ন commands client এবং server এর মধ্যে পার্থক্য করে। উদাহরণস্বরূপ, যখন আপনি টাইপ করুন <code>ls</code> client-এ, client পাঠায় <code>LIST</code> server পর্যন্ত। উল্লেখ্য একটি শেষ জিনিস হল যে directory তালিকা এবং আমরা ডাউনলোড করেছি file প্রতিটি আলাদা সংযোগের মাধ্যমে পাঠানো হয়েছে৷</p><p align="center"><img alt="The data exchanged between the FTP client and the FTP server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849609513.png"/></p></div>

## SMTP: Email পাঠানো হচ্ছে

<div><p>ওয়েব ব্রাউজিং এবং files ডাউনলোড করার মতো, email পাঠানোর জন্য নিজস্ব protocol প্রয়োজন। সহজ মেল স্থানান্তর Protocol (SMTP) একটি মেইল ​​client কিভাবে একটি মেইল ​​server এর সাথে কথা বলে এবং একটি মেইল ​​server কিভাবে অন্যের সাথে কথা বলে।</p><p>SMTP protocol এর সাদৃশ্য হল যখন আপনি একটি প্যাকেজ পাঠাতে স্থানীয় পোস্ট অফিসে যান। আপনি কর্মচারীকে শুভেচ্ছা জানান, তাদের বলুন আপনি কোথায় আপনার প্যাকেজ পাঠাতে চান এবং প্যাকেজটি হস্তান্তরের আগে প্রেরকের তথ্য প্রদান করুন। আপনি যে দেশে আছেন তার উপর নির্ভর করে, আপনাকে আপনার পরিচয়পত্র দেখাতে বলা হতে পারে। এই process একটি SMTP session থেকে খুব আলাদা নয়৷</p><p>আপনার মেল client দ্বারা ব্যবহৃত কিছু commands উপস্থাপন করা যাক যখন এটি একটি email একটি SMTP server এ স্থানান্তর করে:</p><ul><li><code>HELO</code> বা <code>EHLO</code> একটি SMTP session শুরু করে</li><li><code>MAIL FROM</code> প্রেরকের email ঠিকানা নির্দিষ্ট করে</li><li><code>RCPT TO</code> প্রাপকের email ঠিকানা নির্দিষ্ট করে</li><li><code>DATA</code> নির্দেশ করে যে client email বার্তার বিষয়বস্তু পাঠানো শুরু করবে</li><li><code>.</code> email বার্তার সমাপ্তি নির্দেশ করতে নিজেই একটি লাইনে পাঠানো হয়<br/></li></ul><p>নীচের terminal এর মাধ্যমে পাঠানো একটি email এর উদাহরণ দেখায় <code>telnet</code>. SMTP server default দ্বারা TCP port 25 শুনছে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
Connection closed by foreign host.</span></code></pre></div></div><p>স্পষ্টতই, ব্যবহার করে একটি email পাঠানো হচ্ছে <code>telnet</code> বেশ কষ্টকর; যাইহোক, এটি আপনাকে commands আরও ভালভাবে বুঝতে সাহায্য করে যে আপনার email client হুডের নিচে সমস্যা। Wireshark ক্যাপচার রঙে বিনিময় দেখায়; client-এর বার্তাগুলি লাল রঙে, যখন server-এর প্রতিক্রিয়াগুলি নীল রঙে৷</p><p align="center"><img alt="The data exchanged between the client and the SMTP server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849634602.png"/><br/></p><p>এখন যেহেতু আমরা কিছু মৌলিক HTTP, FTP, এবং SMTP commands কভার করেছি, protocols কীভাবে ডিজাইন এবং ব্যবহার করা হয় সে সম্পর্কে আপনার একটি দৃঢ় ধারণা অর্জন করা উচিত। অন্যান্য পাঠ্য-ভিত্তিক protocols, যেমন POP3 এবং IMAP, কীভাবে কাজ করে তা শিখতে সহজ হওয়া উচিত।</p></div>

## POP3: Email গ্রহণ করা হচ্ছে

<div><p>আপনি একটি email পেয়েছেন এবং এটি আপনার স্থানীয় মেল client এ download করতে চান৷ পোস্ট অফিস Protocol সংস্করণ 3 (POP3) client কে server মেলের সাথে যোগাযোগ করতে এবং email বার্তাগুলি পুনরুদ্ধার করার অনুমতি দেওয়ার জন্য ডিজাইন করা হয়েছে৷</p><p>গভীরভাবে প্রযুক্তিগত বিবরণে না গিয়ে, একটি email client SMTP এর উপর নির্ভর করে তার বার্তা পাঠায় এবং POP3 ব্যবহার করে সেগুলি পুনরুদ্ধার করে। SMTP হল পোস্ট অফিসে আপনার খাম বা প্যাকেজ হস্তান্তরের মত, এবং POP3 নতুন চিঠি বা প্যাকেজগুলির জন্য আপনার স্থানীয় মেলবক্স চেক করার অনুরূপ।</p><p align="center"><img alt="POP3 is like a personal mailbox. SMTP is like the Post Office designated box." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1726733700701.svg"/><br/></p><p>কিছু সাধারণ POP3 commands হল:</p><ul><li><code>USER &lt;username&gt;</code> user সনাক্ত করে</li><li><code>PASS &lt;password&gt;</code> user এর password প্রদান করে</li><li><code>STAT</code> বার্তা সংখ্যা এবং মোট আকার অনুরোধ</li><li><code>LIST</code> সমস্ত বার্তা এবং তাদের আকার তালিকা</li><li><code>RETR &lt;message_number&gt;</code> নির্দিষ্ট বার্তা পুনরুদ্ধার করে</li><li><code>DELE &lt;message_number&gt;</code> মুছে ফেলার জন্য একটি বার্তা চিহ্নিত করে</li><li><code>QUIT</code> POP3 session পরিবর্তনগুলি প্রয়োগ করে শেষ হয়, যেমন মুছে ফেলা</li></ul><p>মধ্যে terminal নীচে, আমরা একটি দেখতে পারি POP3 session টেলনেটের উপর। যেহেতু POP3 server শোনে TCP port দ্বারা 110 default, the command সংযোগ করতে TELNET port হয় <code>telnet MACHINE_IP 110</code>. নিচের এক্সচেঞ্জটি আগের টাস্কে পাঠানো email বার্তাটি পুনরুদ্ধার করে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
Connection closed by foreign host.</span></code></pre></div></div><p>network packets ক্যাপচার করা কেউ বিনিময় করা ট্রাফিককে বাধা দিতে সক্ষম হবে। পূর্ববর্তী Wireshark ক্যাপচার অনুযায়ী, লাল রঙের commands client দ্বারা পাঠানো হয়েছে, এবং নীল রঙের লাইনগুলি হল server-এর। এটাও স্পষ্ট যে কেউ ট্রাফিক ক্যাপচার করছে passwords পড়তে পারে।</p><p align="center"><img alt="The data exchanged between the client and the POP3 server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849655900.png"/><br/></p><p>একটি POP3 server এর সাথে সংযোগ করার জন্য authentication প্রয়োজন৷ প্রয়োজনে নিম্নলিখিত login credentials ব্যবহার করুন:</p><ul><li>Username: <code>linda</code></li><li>Password: <code>Pa$$123</code></li></ul></div>

## IMAP: Email সিঙ্ক্রোনাইজ করা হচ্ছে

<div><p>একটি ডিভাইস থেকে কাজ করার সময় POP3 যথেষ্ট, যেমন, আপনার desktop কম্পিউটারে আপনার প্রিয় email client। যাইহোক, আপনি যদি আপনার অফিসের desktop কম্পিউটার থেকে এবং আপনার ল্যাপটপ বা স্মার্টফোন থেকে আপনার email চেক করতে চান? এই পরিস্থিতিতে, আপনার একটি protocol প্রয়োজন যা বার্তাগুলি পুনরুদ্ধার করার পরে মুছে ফেলার পরিবর্তে বার্তাগুলির সিঙ্ক্রোনাইজেশনের অনুমতি দেয়৷ একাধিক ডিভাইস জুড়ে একটি সিঙ্ক্রোনাইজড মেলবক্স বজায় রাখার একটি সমাধান হল ইন্টারনেট মেসেজ অ্যাক্সেস Protocol (IMAP)।</p><p>IMAP পঠিত, সরানো এবং মুছে ফেলা বার্তাগুলিকে সিঙ্ক্রোনাইজ করার অনুমতি দেয়। IMAP আপনি আপনার চেক যখন বেশ সুবিধাজনক email একাধিক মাধ্যমে clients. অপছন্দ POP3, যা কমাতে থাকে server স্টোরেজ হিসাবে email রিমোট থেকে ডাউনলোড এবং মুছে ফেলা হয় server, IMAP হিসাবে আরো স্টোরেজ ব্যবহার করতে থাকে email উপর রাখা হয় server এবং জুড়ে সিঙ্ক্রোনাইজ email clients.</p><p>IMAP protocol commands POP3 protocol commands থেকে আরও জটিল। আমরা নীচে কয়েকটি উদাহরণ তালিকাভুক্ত করি:</p><ul><li><code>LOGIN &lt;username&gt; &lt;password&gt;</code> user প্রমাণীকরণ করে</li><li><code>SELECT &lt;mailbox&gt;</code> কাজ করার জন্য মেলবক্স folder নির্বাচন করে</li><li><code>FETCH &lt;mail_number&gt; &lt;data_item_name&gt;</code> উদাহরণ <code>fetch 3 body[]</code> মেসেজ নম্বর 3, header এবং বডি আনতে।</li><li><code>MOVE &lt;sequence_set&gt; &lt;mailbox&gt;</code> নির্দিষ্ট বার্তাগুলিকে অন্য মেইলবক্সে নিয়ে যায়</li><li><code>COPY &lt;sequence_set&gt; &lt;data_item_name&gt;</code> অন্য মেইলবক্সে নির্দিষ্ট বার্তা কপি করে</li><li><code>LOGOUT</code> logs আউট</li></ul><p>IMAP server TCP port 143-এ default শুনেছে জেনে আমরা ব্যবহার করব <code>telnet</code> সংযোগ করতে <code>MACHINE_IP</code>এর port 143 এবং আমরা আগের টাস্কে যে বার্তাটি পাঠিয়েছিলাম তা আনুন।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
Connection closed by foreign host.</span></code></pre></div></div><p>নীচের স্ক্রিনশট client এবং server এর মধ্যে আদান-প্রদান করা বার্তাগুলিকে দেখায় যেমনটি Wireshark থেকে দেখা গেছে৷ client শুধুমাত্র লাল রঙে দেখানো চারটি commands পাঠাতে হবে এবং "দীর্ঘ" server প্রতিক্রিয়াগুলি নীল রঙে দেখানো হয়েছে৷</p><p align="center"><img alt="The data exchanged between the client and the IMAP server as captured by Wireshark." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1719849677604.png"/><br/></p></div>

## উপসংহার

<div><p>আগের ঘরে আমরা আলোচনা করেছি TELNET protocol; এই রুম অন্যান্য মৌলিক উপর দৃষ্টি নিবদ্ধ করে protocols: DNS, HTTP, FTP, SMTP, POP3, এবং IMAP. সঙ্গে protocols আচ্ছাদিত, আমরা এখন কিভাবে একটি ভাল বোঝার আছে domain নামগুলি সমাধান করা হয়, কীভাবে ওয়েব পৃষ্ঠাগুলি পরিবেশন করা হয় এবং কীভাবে email পাঠানো এবং গ্রহণ করা হয়। এই রুমের আরেকটি প্রাথমিক উদ্দেশ্য হল আপনাকে একটি ভাল বোঝার জন্য কিভাবে a protocol গ্রাফিকাল ইন্টারফেসের পিছনে ফাংশন।</p><p>নীচের table default port সংখ্যাগুলিকে সংক্ষিপ্ত করে যেগুলি protocols আমরা এখন পর্যন্ত কভার করেছি৷</p><div class="table-scroll-wrapper"><table class="table table-bordered"><thead><tr><th><strong>Protocol</strong></th><th><strong>পরিবহন Protocol</strong></th><th><strong>Default Port নম্বর</strong></th></tr></thead><tbody><tr><td>TELNET</td><td>TCP</td><td>23</td></tr><tr><td>DNS</td><td>UDP বা TCP</td><td>53</td></tr><tr><td>HTTP</td><td>TCP</td><td>80</td></tr><tr><td>HTTPS</td><td>TCP</td><td>443</td></tr><tr><td>FTP</td><td>TCP</td><td>21</td></tr><tr><td>SMTP</td><td>TCP</td><td>25</td></tr><tr><td>POP3</td><td>TCP</td><td>110</td></tr><tr><td>IMAP</td><td>TCP</td><td>143</td></tr></tbody></table></div></div>
