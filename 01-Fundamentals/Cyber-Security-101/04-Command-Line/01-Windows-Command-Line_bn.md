# Windows Command Line

## ভূমিকা

<div><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/HiuSUGBZt0Cw4Jt_mCD7kQ/embed"></iframe></p><p>প্রত্যেকেই একটি গ্রাফিক্যাল user interface (GUI) পছন্দ করে যতক্ষণ না তারা একটি command-line interface (CLI) আয়ত্ত করে। এর অনেক কারণ রয়েছে। একটি কারণ হল যে GUI সাধারণত স্বজ্ঞাত হয়। যদি কেউ আপনাকে একটি GUI interface অফার করে যার সাথে আপনি অপরিচিত, আপনি দ্রুত ঘুরে ঘুরে একটি অ-তুচ্ছ অংশ আবিষ্কার করতে পারেন। এটিকে একটি CLI, অর্থাৎ একটি প্রম্পটের সাথে ডিল করার সাথে তুলনা করুন।</p><p>CLI ইন্টারফেসে সাধারণত একটি শেখার বক্ররেখা থাকে; যাইহোক, আপনি command line আয়ত্ত করার সাথে সাথে আপনি এটিকে দ্রুত এবং আরও কার্যকরী পাবেন। এই তুচ্ছ উদাহরণটি বিবেচনা করুন: গ্রাফিকাল desktop ব্যবহার করে আপনার IP address খুঁজে পেতে আপনাকে কতগুলি ক্লিক করতে হবে? command-line interface ব্যবহার করে, আপনাকে কীবোর্ড থেকে হাত তুলতেও হবে না। ধরা যাক আপনি আপনার IP address পুনরায় পরীক্ষা করতে চান। আপনার স্ক্রিনের প্রতিটি কোণায় মাউস পয়েন্টার সরানোর পরিবর্তে আপনাকে একই command ইস্যু করতে হবে।</p><p>গতি এবং দক্ষতা ছাড়াও একটি CLI ব্যবহার করার আরও অনেক সুবিধা রয়েছে৷ আমরা কয়েকটি উল্লেখ করব:</p><ul><li><strong>সম্পদের ব্যবহার কম</strong>: CLI-এর জন্য গ্রাফিক্স-নিবিড় GUI-এর তুলনায় কম system সংস্থান প্রয়োজন। অন্য কথায়, আপনি আপনার CLI system পুরানো hardware বা সীমিত মেমরি সহ সিস্টেমে চালাতে পারেন। আপনি যদি cloud কম্পিউটিং ব্যবহার করেন, তাহলে আপনার system কম সম্পদের প্রয়োজন হবে, যার ফলে আপনার বিল কম হবে।</li><li><strong>অটোমেশন</strong>: আপনি GUI কাজগুলিকে স্বয়ংক্রিয় করতে পারলে, commands এর সাথে একটি ব্যাচ file বা script তৈরি করা আপনার পুনরাবৃত্তি করা অনেক সহজ।</li><li><strong>দূরবর্তী ব্যবস্থাপনা</strong>: CLI একটি দূরবর্তী system যেমন একটি server, router, বা একটি IoT ডিভাইস পরিচালনা করতে SSH ব্যবহার করা খুব সুবিধাজনক করে তোলে৷ এই পদ্ধতিটি ধীর network গতি এবং সীমিত সংস্থান সহ সিস্টেমে ভাল কাজ করে।</li></ul><h2><span>শেখার উদ্দেশ্য</span></h2><p>এই ঘরের উদ্দেশ্য হল MS Windows Command প্রম্পট কীভাবে ব্যবহার করতে হয় তা শেখানো <code>cmd.exe</code>, default command-line দোভাষী Windows পরিবেশে। আমরা শিখব কিভাবে command line ব্যবহার করতে হয়:</p><ul><li>মৌলিক system তথ্য প্রদর্শন করুন</li><li>network configuration পরীক্ষা করুন এবং সমস্যা সমাধান করুন</li><li>files এবং ফোল্ডারগুলি পরিচালনা করুন৷</li><li>processes চলমান পরীক্ষা করুন</li></ul><h2><span>রুম পূর্বশর্ত</span></h2><p>এই রুম শুরু করার আগে, আপনি শেষ করা উচিত ছিল <a href="#">Windows এবং AD মৌলিক বিষয়গুলি</a> মডিউল</p><p>চাপুন <strong>ল্যাব মেশিন চালু করুন</strong> button নীচে।

</p>

টিপে অ্যাটাকবক্সটি শুরু করুন <strong>AttackBox শুরু করুন</strong> এই পৃষ্ঠার শীর্ষে button। অ্যাটাকবক্স মেশিনটি স্প্লিট-স্ক্রিন ভিউতে শুরু হবে। যদি এটি দৃশ্যমান না হয় তবে নীল ব্যবহার করুন <strong>বিভক্ত দৃশ্য দেখান</strong> পৃষ্ঠার শীর্ষে button।<p></p><p>আপনি সংযুক্ত করতে AttackBox-এ SSH client ব্যবহার করতে পারেন <code>MACHINE_IP</code> নিম্নলিখিত credentials সহ:</p><ul><li>Username: <code>user</code></li><li>Password: <code>CyberLab123!</code></li></ul><h4>অ্যাটাকবক্স থেকে একটি SSH সংযোগ স্থাপন করা হচ্ছে</h4><p>আপনি যদি প্রথমবার অ্যাটাকবক্স থেকে একটি টার্গেট system-এর সাথে একটি SSH সংযোগ শুরু করেন, তাহলে পদক্ষেপগুলি নীচের স্ক্রিনশটে দেখানো হয়েছে, এবং সেগুলি নিম্নরূপ:</p><ol><li>1 দিয়ে চিহ্নিত terminal icon-এ ক্লিক করে AttackBox-এর terminal শুরু করুন।</li><li>টার্গেট VM এর সাথে সংযোগ করতে, command জারি করুন <code>ssh user@MACHINE_IP</code> হিসাবে <code>user</code> এই ক্ষেত্রে username হল।</li><li>কারণ এই টার্গেট VM-এ আপনার প্রথমবার সংযোগ হচ্ছে, আপনাকে এই সংযোগে বিশ্বাস করতে বলা হবে৷ দিয়ে উত্তর দিন <strong>হ্যাঁ</strong> 3 দিয়ে চিহ্নিত।</li><li>আপনার password লিখুন <code>CyberLab123!</code>. দয়া করে মনে রাখবেন যে password আপনি এটি টাইপ করার সাথে সাথে প্রদর্শিত হবে না।</li></ol><p align="center"><img alt="Starting the terminal on the AttackBox and connecting the target VM using SSH." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1724312337656.png"/></p></div>

## মৌলিক System তথ্য

<div><p align="center"><img alt="MS Windows computer screen saying Hi to the user." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1718097946516"/></p><p>commands জারি করার আগে, আমাদের মনে রাখা উচিত যে আমরা শুধুমাত্র Windows Path এর মধ্যে commands জারি করতে পারি। আপনি command ইস্যু করতে পারেন <code>set</code> command line থেকে আপনার path চেক করতে। নীচের terminal output path দেখায় যেখানে MS Windows commands চালানো হবে, যেমনটি দিয়ে শুরু হওয়া লাইন দ্বারা নির্দেশিত <code>Path=</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;set
ALLUSERSPROFILE=C:\ProgramData
[...]
LOGNAME=strategos
NUMBER_OF_PROCESSORS=2
OS=Windows_NT
Path=C:\Windows\system32;C:\Windows;C:\Windows\System32\Wbem;C:\Windows\System32\WindowsPowerShell\v1.0\;C:\Windows\System32\OpenSSH\;C:\Windows\system32\config\systemprofile\AppData\Local\Microsoft\WindowsApps;C:\Users\strategos\AppData\Local\Microsoft\WindowsApps;
[...]</span></code></pre></div></div><p>চলুন ব্যবহার করা যাক <code>ver</code> command operating system (OS) সংস্করণ নির্ধারণ করতে। নীচের terminal একটি উদাহরণ output দেখায়৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;ver                                                                                                                                              
Microsoft Windows [Version 10.0.17763.1821]</span></code></pre></div></div><p>যথেষ্ট ওয়ার্মিং আপ। আসুন system সম্পর্কে আরও গভীর তথ্য আবিষ্কার করি। আমরা চালাতে পারি <code>systeminfo</code> command system সম্পর্কে বিভিন্ন তথ্য যেমন OS তথ্য, system বিবরণ, প্রসেসর এবং মেমরি তালিকাভুক্ত করতে। নীচের terminal প্রদর্শিত output এর একটি স্নিপেট দেখায়৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;systeminfo

Host Name:                 WIN-SRV-2019
OS Name:                   Microsoft Windows Server 2019 Datacenter
OS Version:                10.0.17763 N/A Build 17763
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Server
OS Build Type:             Multiprocessor Free
[...]</span></code></pre></div></div><p>এগিয়ে যাওয়ার আগে, কয়েকটি কৌশল উল্লেখ করা ভাল।</p><p>প্রথমত, আপনি এটি মাধ্যমে পাইপ করতে পারেন <code>more</code> যদি output খুব দীর্ঘ হয়। তারপর, আপনি স্পেস বার button টিপে এটিকে পৃষ্ঠার পর পৃষ্ঠা দেখতে পারেন। এটি প্রদর্শন করতে, দৌড়ানোর চেষ্টা করুন <code>driverquery</code> এবং দৌড়ের সাথে তুলনা করুন <code>driverquery | more</code>. পরবর্তীতে, আপনি output পৃষ্ঠাটি পৃষ্ঠা অনুসারে প্রদর্শন করতে পারেন এবং আপনি এটি ব্যবহার করে প্রস্থান করতে পারেন <code>CTRL + C</code>.</p><ul><li><code>help</code> - একটি নির্দিষ্ট command এর জন্য সহায়তা তথ্য প্রদান করে</li><li><code>cls</code> - Command প্রম্পট স্ক্রীন সাফ করে।</li></ul></div>

## Network সমস্যা সমাধান

<div><p>আমাদের মধ্যে বেশিরভাগই MS Windows network configuration থেকে GUI interface খুঁজতে অভ্যস্ত। command-line interface অনেক নেটওয়ার্কিং-সম্পর্কিত commands প্রদান করে আপনার বর্তমান configuration সন্ধান করতে, চলমান সংযোগগুলি পরীক্ষা করতে এবং নেটওয়ার্কিং সমস্যাগুলির সমাধান করতে।</p><h2><span>Network Configuration</span></h2><p>আপনি ব্যবহার করে আপনার network তথ্য পরীক্ষা করতে পারেন <code>ipconfig</code>. নীচের terminal output আমাদের IP address, subnet মাস্ক এবং default গেটওয়ে দেখায়৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;ipconfig

Windows IP Configuration

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . : eu-west-1.compute.internal
   Link-local IPv6 Address . . . . . : fe80::90df:4861:ba40:f2a8%4
   IPv4 Address. . . . . . . . . . . : 10.10.230.237
   Subnet Mask . . . . . . . . . . . : 255.255.0.0
   Default Gateway . . . . . . . . . : 10.10.0.1</span></code></pre></div></div><p>আপনিও ব্যবহার করতে পারেন <code>ipconfig /all</code> আপনার network configuration সম্পর্কে আরও তথ্যের জন্য। নীচের terminal তে যেমন দেখানো হয়েছে, আমরা আমাদের DNS servers দেখতে পারি এবং নিশ্চিত করতে পারি যে DHCP সক্ষম হয়েছে৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;ipconfig /all

Ethernet adapter Ethernet 3:

   Connection-specific DNS Suffix  . : eu-west-1.compute.internal
   Description . . . . . . . . . . . : Amazon Elastic Network Adapter
   Physical Address. . . . . . . . . : 02-B7-DF-1D-0D-99
   DHCP Enabled. . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . : Yes
   Link-local IPv6 Address . . . . . : fe80::90df:4861:ba40:f2a8%4(Preferred) 
   IPv4 Address. . . . . . . . . . . : 10.10.230.237(Preferred) 
   Subnet Mask . . . . . . . . . . . : 255.255.0.0
   Lease Obtained. . . . . . . . . . : Wednesday, May 1, 2024 2:38:05 PM
   Lease Expires . . . . . . . . . . : Wednesday, May 1, 2024 4:08:07 PM
   Default Gateway . . . . . . . . . : 10.10.0.1
   DHCP Server . . . . . . . . . . . : 10.10.0.1
   DHCPv6 IAID . . . . . . . . . . . : 134353458
   DHCPv6 Client DUID. . . . . . . . : 00-01-00-01-27-E3-D1-2B-0E-F8-30-D0-72-3F
   DNS Servers . . . . . . . . . . . : 10.0.0.2
   NetBIOS over Tcpip. . . . . . . . : Enabled</span></code></pre></div></div><h2><span>Network সমস্যা সমাধান</span></h2><p>একটি সাধারণ সমস্যা সমাধানের কাজ হল server ইন্টারনেটে একটি নির্দিষ্ট server অ্যাক্সেস করতে পারে কিনা তা পরীক্ষা করা৷ command syntax হল <code>ping target_name</code>. ping-pong দ্বারা অনুপ্রাণিত হয়ে, আমরা একটি নির্দিষ্ট ICMP packet পাঠাই এবং একটি response শুনি। যদি একটি response প্রাপ্ত হয়, আমরা জানি যে আমরা লক্ষ্যে পৌঁছাতে পারি এবং লক্ষ্য আমাদের পৌঁছাতে পারে।</p><p>আমরা পৌঁছান কিনা তা খুঁজে বের করা যাক <code>example.com</code>. নীচের terminal output-এ, আমরা দেখতে পাচ্ছি যে আমরা সফলভাবে চারটি উত্তর পেয়েছি৷ উপরন্তু, আমরা কিছু পরিসংখ্যান পেয়েছি; উদাহরণস্বরূপ, গড় রাউন্ড ট্রিপ সময় 78 মিলিসেকেন্ড।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;ping example.com

Pinging example.com [93.184.215.14] with 32 bytes of data:
Reply from 93.184.215.14: bytes=32 time=78ms TTL=52
Reply from 93.184.215.14: bytes=32 time=78ms TTL=52
Reply from 93.184.215.14: bytes=32 time=78ms TTL=52
Reply from 93.184.215.14: bytes=32 time=78ms TTL=52

Ping statistics for 93.184.215.14:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
Approximate round trip times in milli-seconds:
    Minimum = 78ms, Maximum = 78ms, Average = 78ms</span></code></pre></div></div><p>সমস্যা সমাধানের জন্য আরেকটি মূল্যবান হাতিয়ার <code>tracert</code>, যার জন্য দাঁড়ায় <em>ট্রেস রুট</em>. command <code>tracert target_name</code> টার্গেটে পৌঁছানোর জন্য network পথ অতিক্রম করে। আরও বিশদ বিবরণ না নিয়ে, এটি path-এর রাউটারগুলি packet ড্রপ করলে আমাদেরকে অবহিত করবে বলে আশা করে কারণ এটির টাইম-টু-লাইভ (TTL) শূন্যে পৌঁছেছে। নীচের terminal output দেখায় যে আমরা আমাদের লক্ষ্যে পৌঁছানোর আগে 15টি রাউটার অতিক্রম করেছি।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;tracert example.com

Tracing route to example.com [93.184.215.14]
over a maximum of 30 hops:

  1    59 ms    32 ms    42 ms  ec2-3-248-240-3.eu-west-1.compute.amazonaws.com [3.248.240.3]
  2     *        *        *     Request timed out.
  3     *        *        *     Request timed out.
  4     *        *        *     Request timed out.
  5     *        *        *     Request timed out.
  6     *        *        *     Request timed out.
  7     *        *        *     Request timed out.
  8     *        *        *     Request timed out.
  9    &lt;1 ms    13 ms    &lt;1 ms  100.100.2.56
 10    15 ms    11 ms    11 ms  ae-42.a03.londen12.uk.bb.gin.ntt.net [131.103.117.104]
 11    17 ms    11 ms    12 ms  ae-14.r20.londen12.uk.bb.gin.ntt.net [129.250.3.248]
 12    81 ms    80 ms    80 ms  ae-7.r20.nwrknj03.us.bb.gin.ntt.net [129.250.6.147]
 13    83 ms    83 ms    86 ms  ae-0.a02.nycmny17.us.bb.gin.ntt.net [129.250.3.9]
 14    79 ms    79 ms    96 ms  ce-0-3-0.a02.nycmny17.us.ce.gin.ntt.net [128.241.1.14]
 15    81 ms    86 ms    79 ms  ae-67.core1.nyd.edgecastcdn.net [152.195.68.135]
 16    78 ms    78 ms    78 ms  93.184.215.14

Trace complete.</span></code></pre></div></div><h2><span>আরও নেটওয়ার্কিং Commands</span></h2><p>একটি নেটওয়ার্কিং command জানার যোগ্য <code>nslookup</code>. এটি একটি হোস্ট বা domain সন্ধান করে এবং এটির IP address প্রদান করে৷ syntax <code>nslookup example.com</code> দেখবে <code>example.com</code> default নাম server ব্যবহার করে; তবে, <code>nslookup example.com 1.1.1.1</code> server নামটি ব্যবহার করবে <code>one.one.one.one</code>. নীচের terminal commands উভয়ের output দেখায়। ফলাফল অভিন্ন; যাইহোক, আপনি দেখতে পাচ্ছেন যে উত্তরগুলি ভিন্ন নাম servers থেকে পুনরুদ্ধার করা হয়েছে৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;nslookup example.com
Server:  ip-10-0-0-2.eu-west-1.compute.internal
Address:  10.0.0.2

Non-authoritative answer:
Name:    example.com
Addresses:  2606:2800:21f:cb07:6820:80da:af6b:8b2c
          93.184.215.14

C:&gt;nslookup example.com 1.1.1.1
Server:  one.one.one.one
Address:  1.1.1.1

Non-authoritative answer:
Name:    example.com
Addresses:  2606:2800:21f:cb07:6820:80da:af6b:8b2c
          93.184.215.14</span></code></pre></div></div><p>আমরা এই ঘরে যে চূড়ান্ত নেটওয়ার্কিং command কভার করব তা হল <code>netstat</code>. এই command বর্তমান network সংযোগ এবং শোনার ports প্রদর্শন করে। একটি মৌলিক <code>netstat</code> command কোন arguments ছাড়াই আপনাকে প্রতিষ্ঠিত সংযোগগুলি দেখাবে, যেমনটি নীচে দেখানো হয়েছে৷ এই ক্ষেত্রে, আমাদের শুধুমাত্র একটি SSH সংযোগ আছে; আমরা খুঁজে পেয়েছি এটি SSH কারণ এটি port 22 এর সাথে আবদ্ধ৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;netstat

Active Connections

  Proto  Local Address          Foreign Address        State
  TCP    10.10.230.237:22       ip-10-11-81-126:53486  ESTABLISHED</span></code></pre></div></div><p>আপনি যদি অন্য options সম্পর্কে আগ্রহী হন, চালান <code>netstat /?</code> সাহায্য পৃষ্ঠা প্রদর্শন করতে। আমরা নিম্নলিখিত options জন্য বেছে নিয়েছি:</p><ul><li><code>-a</code> সমস্ত প্রতিষ্ঠিত সংযোগ এবং শোনা ports প্রদর্শন করে</li><li><code>-b</code> program প্রতিটি শোনার সাথে যুক্ত port এবং প্রতিষ্ঠিত সংযোগ দেখায়</li><li><code>-o</code> সংযোগের সাথে যুক্ত process ID (PID) প্রকাশ করে</li><li><code>-n</code> ঠিকানা এবং port সংখ্যার জন্য একটি সংখ্যাসূচক ফর্ম ব্যবহার করে</li></ul><p>আমরা এই চারটি options একত্রিত করি এবং কার্যকর করি <code>netstat -abon</code> command. ফলাফলটি বেশ দীর্ঘ, কিন্তু আমরা নীচের terminal-এ প্রথম কয়েকটি লাইন প্রদর্শন করি। এটা এখন স্পষ্ট যে নির্বাহযোগ্য <code>sshd.exe</code> প্রথম লাইনে দেখানো হিসাবে, port 22-এ আগত সংযোগগুলি শোনার জন্য দায়ী৷ আমরা প্রতিটি সংযোগের সাথে যুক্ত process ID (PID) দেখতে পারি।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;netstat -abon

Active Connections

  Proto  Local Address          Foreign Address        State           PID 
  TCP    0.0.0.0:22             0.0.0.0:0              LISTENING       2116
 [sshd.exe]
  TCP    0.0.0.0:135            0.0.0.0:0              LISTENING       820
  RpcSs 
 [svchost.exe]
[...]
  TCP    0.0.0.0:49669          0.0.0.0:0              LISTENING       2036
 [spoolsv.exe]
  TCP    0.0.0.0:49670          0.0.0.0:0              LISTENING       584 
 Can not obtain ownership information
  TCP    0.0.0.0:49686          0.0.0.0:0              LISTENING       592
 [lsass.exe]
  TCP    10.10.230.237:22       10.11.81.126:53486     ESTABLISHED     2116 
 [sshd.exe]
 [...]</span></code></pre></div></div></div>

## File এবং ডিস্ক ব্যবস্থাপনা

<div><p>আপনি মৌলিক system তথ্য দেখতে এবং network configuration চেক করতে শিখেছেন। এখন, আসুন আবিষ্কার করি কিভাবে directories ব্রাউজ করা যায় এবং files চারদিকে সরানো যায়।</p><h2><span>Directories এর সাথে কাজ করা</span></h2><p>আপনি ব্যবহার করতে পারেন <code>cd</code> বর্তমান ড্রাইভ এবং directory প্রদর্শন করতে parameters ছাড়া। এটি system জিজ্ঞাসা করার সমতুল্য, <em>আমি কোথায়?</em></p><p>আপনি শিশু directories ব্যবহার করে দেখতে পারেন <code>dir</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\Users\strategos&gt;cd
C:\Users\strategos

C:\Users\strategos&gt;dir 
 Volume in drive C has no label. 
 Volume Serial Number is A8A4-C362

 Directory of C:\Users\strategos

05/01/2024  02:40 PM    &lt;DIR&gt;          .
05/01/2024  02:40 PM    &lt;DIR&gt;          ..
11/14/2018  06:56 AM    &lt;DIR&gt;          Desktop
05/01/2024  02:40 PM    &lt;DIR&gt;          Documents
09/15/2018  07:19 AM    &lt;DIR&gt;          Downloads
09/15/2018  07:19 AM    &lt;DIR&gt;          Favorites
09/15/2018  07:19 AM    &lt;DIR&gt;          Links
09/15/2018  07:19 AM    &lt;DIR&gt;          Music
09/15/2018  07:19 AM    &lt;DIR&gt;          Pictures
09/15/2018  07:19 AM    &lt;DIR&gt;          Saved Games
09/15/2018  07:19 AM    &lt;DIR&gt;          Videos
               0 File(s)              0 bytes
              11 Dir(s)  14,984,953,856 bytes free</span></code></pre></div></div><p>উল্লেখ্য যে আপনি নিম্নলিখিত options এর সাথে ব্যবহার করতে পারেন <code>dir</code>:</p><ul><li><code>dir /a</code> - লুকানো এবং system files পাশাপাশি প্রদর্শন করে।</li><li><code>dir /s</code> - বর্তমান directory এবং সমস্ত সাবডিরেক্টরিতে files প্রদর্শন করে।</li></ul><p>আপনি টাইপ করতে পারেন <code>tree</code> শিশু directories এবং সাবডিরেক্টরিগুলিকে দৃশ্যতভাবে উপস্থাপন করতে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\Users\strategos&gt;tree
Folder PATH listing
Volume serial number is A8A4-C362
C:.
├───Desktop
├───Documents
├───Downloads
├───Favorites
├───Links
├───Music
├───Pictures
├───Saved Games
└───Videos</span></code></pre></div></div><p>আপনি command ব্যবহার করে যেকোনো directory পরিবর্তন করতে পারেন <code>cd target_directory</code>; এটি ডাবল ক্লিক করার সমতুল্য <code>target_directory</code> আপনার desktop-এ। উপরন্তু, আপনি ব্যবহার করতে পারেন <code>cd ..</code> এক স্তর উপরে যেতে। নিচের terminal output-এ একটি উদাহরণ দেখানো হয়েছে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;cd
C:\

C:\&gt;cd Users

C:\Users&gt;cd 
C:\Users 

C:\Users&gt;cd .. 

C:\&gt;cd 
C:\ </span></code></pre></div></div><p>একটি directory তৈরি করতে, ব্যবহার করুন <code>mkdir directory_name</code>; <code>mkdir</code> জন্য দাঁড়ায় <em>directory তৈরি করুন</em>. একটি directory মুছে ফেলতে, ব্যবহার করুন <code>rmdir directory_name</code>; <code>rmdir</code> জন্য দাঁড়ায় <em>directory সরান</em>. নীচের terminal output একটি directory তৈরি এবং মুছে ফেলা দেখায়৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\example&gt;mkdir backup_files

strategos@WIN-SRV-2019 C:\example&gt;dir
 Directory of C:\example

05/02/2024  07:36 AM    &lt;DIR&gt;          .
05/02/2024  07:36 AM    &lt;DIR&gt;          ..
05/02/2024  07:36 AM    &lt;DIR&gt;          backup_files
               0 File(s)              0 bytes
               3 Dir(s)  14,984,724,480 bytes free

C:\example&gt;rmdir backup_files

C:\example&gt;dir 
 Directory of C:\example

05/02/2024  07:36 AM    &lt;DIR&gt;          .
05/02/2024  07:36 AM    &lt;DIR&gt;          ..
               0 File(s)              0 bytes
               2 Dir(s)  14,984,724,480 bytes free</span></code></pre></div></div><h2><span>Files এর সাথে কাজ করা</span></h2><p>আপনি command line এর সাথে কাজ করছেন। আপনি একটি নির্দিষ্ট পাঠ্য file এর বিষয়বস্তু সম্পর্কে আগ্রহী। আপনি সহজেই files পাঠ্য command এর সাথে দেখতে পারেন <code>type</code>. এই command পর্দায় file পাঠ্যের বিষয়বস্তু ডাম্প করবে; এটি files এর জন্য সুবিধাজনক যেটি আপনার terminal উইন্ডোতে ফিট করে৷ আপনি বিবেচনা করতে চাইতে পারেন <code>more</code> দীর্ঘ পাঠ্যের জন্য files। এই command আপনার terminal উইন্ডোটি পূরণ করতে যথেষ্ট পাঠ্য file বিষয়বস্তু প্রদর্শন করবে। অন্য কথায়, দীর্ঘ টেক্সটের জন্য files, <code>more</code> একটি একক পৃষ্ঠা প্রদর্শন করবে এবং আপনার প্রেস করার জন্য অপেক্ষা করবে <code>Spacebar</code> এক পৃষ্ঠার দ্বারা সরানো (পৃষ্ঠাটি উল্টানো) বা <code>Enter</code> এক লাইন দ্বারা সরানো</p><p>দ <code>copy</code> command আপনাকে files এক স্থান থেকে অন্য স্থানে অনুলিপি করতে দেয়। নিম্নলিখিত terminal output একটি উদাহরণ প্রদান করে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\example&gt;dir
 Directory of C:\example

05/02/2024  08:12 AM    &lt;DIR&gt;          .
05/02/2024  08:12 AM    &lt;DIR&gt;          ..
05/02/2024  07:57 AM                17 test.txt
               1 File(s)             17 bytes
               2 Dir(s)  14,983,409,664 bytes free

C:\example&gt;copy test.txt test2.txt
        1 file(s) copied.

C:\example&gt;dir
 Directory of C:\example

05/02/2024  08:12 AM    &lt;DIR&gt;          .
05/02/2024  08:12 AM    &lt;DIR&gt;          ..
05/02/2024  07:57 AM                17 test.txt
05/02/2024  07:57 AM                17 test2.txt
               2 File(s)             34 bytes
               2 Dir(s)  14,983,409,664 bytes free</span></code></pre></div></div><p>একইভাবে, আপনি ব্যবহার করে files সরাতে পারেন <code>move</code> command. নিচের terminal output-এ একটি উদাহরণ দেখানো হয়েছে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\example&gt;dir
 Directory of C:\example

05/02/2024  08:12 AM    &lt;DIR&gt;          .
05/02/2024  08:12 AM    &lt;DIR&gt;          ..
05/02/2024  07:57 AM                17 test.txt
05/02/2024  07:57 AM                17 test2.txt
               2 File(s)             34 bytes
               2 Dir(s)  14,983,409,664 bytes free

C:\example&gt;move test2.txt .. 
        1 file(s) moved. 

C:\example&gt;dir 
 Directory of C:\example

05/02/2024  08:13 AM    &lt;DIR&gt;          .
05/02/2024  08:13 AM    &lt;DIR&gt;          ..
05/02/2024  07:57 AM                17 test.txt
               1 File(s)             17 bytes
               2 Dir(s)  14,983,409,664 bytes free</span></code></pre></div></div><p>অবশেষে, আমরা ব্যবহার করে একটি file মুছে ফেলতে পারি <code>del</code> বা <code>erase</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\example&gt;dir
 Directory of C:\example

05/02/2024  08:16 AM    &lt;DIR&gt;          .
05/02/2024  08:16 AM    &lt;DIR&gt;          ..
05/02/2024  07:57 AM                17 test.txt
05/02/2024  07:57 AM                17 test2.txt
               2 File(s)             34 bytes
               2 Dir(s)  14,983,409,664 bytes free

C:\example&gt;erase test2.txt

C:\example&gt;dir 
 Directory of C:\example

05/02/2024  08:16 AM    &lt;DIR&gt;          .
05/02/2024  08:16 AM    &lt;DIR&gt;          ..
05/02/2024  07:57 AM                17 test.txt
               1 File(s)             17 bytes
               2 Dir(s)  14,983,409,664 bytes free</span></code></pre></div></div><p>আমরা ওয়াইল্ডকার্ড অক্ষর ব্যবহার করতে পারেন <code>*</code> একাধিক files উল্লেখ করতে। যেমন, <code>copy *.md C:\Markdown</code> এক্সটেনশন সহ সমস্ত files কপি করবে <code>md</code> directory পর্যন্ত <code>C:\Markdown</code>.</p><p>এই commands কাজ করার সময়. নীচের প্রশ্নটি আপনাকে C ড্রাইভের শীর্ষে ট্রেজার নামক folder এর ভিতরে হান্ট নামে একটি file খুঁজে পেতে বলেছে৷ root দিয়ে শুরু করুন <code>cd \</code> এবং ব্যবহার করুন <code>dir</code> চারপাশে তাকাতে আপনি যখন folder খুঁজে পান, তখন এটিতে যান <code>cd</code> এবং ব্যবহার করুন <code>type</code> file পড়তে। যদি একটি command আটকে থাকে, তাহলে Ctrl+C টিপুন এবং আবার চেষ্টা করুন।</p></div>

## টাস্ক এবং Process ব্যবস্থাপনা

<div><p>আপনাকে অবশ্যই MS Windows টাস্ক ম্যানেজারের সাথে পরিচিত হতে হবে এবং অ-প্রতিক্রিয়াশীল processes হত্যার সাথে পরিচিত হতে পারে৷ আসুন জেনে নেই কিভাবে command line ব্যবহার করে অনুরূপ কার্যকারিতা অর্জন করা যায়।</p><p>আমরা চলমান processes ব্যবহার করে তালিকা করতে পারি <code>tasklist</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;tasklist

Image Name                     PID Session Name        Session#    Mem Usage 
========================= ======== ================ =========== ============
System Idle Process              0 Services                   0          8 K
System                           4 Services                   0         88 K
Registry                        84 Services                   0     50,700 K
smss.exe                       276 Services                   0      1,132 K
csrss.exe                      372 Services                   0      5,264 K
wininit.exe                    448 Services                   0      6,892 K
csrss.exe                      456 Console                    1      5,028 K
winlogon.exe                   516 Console                    1     11,144 K
services.exe                   584 Services                   0      7,492 K
lsass.exe                      592 Services                   0     16,108 K
svchost.exe                    704 Services                   0     23,432 K
fontdrvhost.exe                736 Console                    1      4,256 K
[...]</span></code></pre></div></div><p>কিছু ফিল্টারিং সহায়ক কারণ output খুব দীর্ঘ হবে বলে আশা করা হচ্ছে৷ আপনি ব্যবহার করে সহায়তা পৃষ্ঠা প্রদর্শন করে সমস্ত উপলব্ধ ফিল্টার পরীক্ষা করতে পারেন <code>tasklist /?</code>. ধরা যাক যে আমরা এর সাথে সম্পর্কিত কাজগুলি অনুসন্ধান করতে চাই <code>sshd.exe</code>, আমরা command এর সাথে এটি করতে পারি <code>tasklist /FI "imagename eq sshd.exe"</code>. উল্লেখ্য যে <code>/FI</code> ফিল্টার সেট করতে ব্যবহৃত হয় <em>ছবির নাম সমান</em><code>sshd.exe</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;tasklist /FI "imagename eq sshd.exe"

Image Name                     PID Session Name        Session#    Mem Usage
========================= ======== ================ =========== ============
sshd.exe                      2116 Services                   0      6,992 K
sshd.exe                      2712 Services                   0      7,668 K
sshd.exe                      4752 Services                   0      7,372 K</span></code></pre></div></div><p>process ID (PID) পরিচিত, আমরা ব্যবহার করে যেকোনো কাজ শেষ করতে পারি <code>taskkill /PID target_pid</code>. উদাহরণস্বরূপ, যদি আমরা process কে PID দিয়ে হত্যা করতে চাই <code>4567</code>, আমরা command জারি করব <code>taskkill /PID 4567</code>.</p></div>

## উপসংহার

<div><p>এই রুমে, আমরা command line এর উপর নেটওয়ার্কযুক্ত system অ্যাক্সেস করার জন্য সবচেয়ে ব্যবহারিক commands-এর উপর ফোকাস করেছি।</p><p>আমরা ইচ্ছাকৃতভাবে কয়েকটি সাধারণ commands বাদ দিয়েছি কারণ আমরা তাদের একটি শিক্ষানবিস রুমে অন্তর্ভুক্ত করার জন্য প্রকৃত মূল্য দেখতে পাইনি। আমরা সেগুলি নীচে উল্লেখ করেছি যাতে আপনি জানেন যে command line অন্যান্য কাজের জন্য ব্যবহার করা যেতে পারে৷</p><ul><li><code>chkdsk</code>: ত্রুটি এবং খারাপ সেক্টরের জন্য file system এবং ডিস্ক ভলিউম পরীক্ষা করে।</li><li><code>driverquery</code>: ইনস্টল করা ডিভাইস ড্রাইভারের একটি তালিকা প্রদর্শন করে।</li><li><code>sfc /scannow</code>: দুর্নীতির জন্য system files স্ক্যান করে এবং সম্ভব হলে মেরামত করে।</li></ul><p>পূর্ববর্তী কাজগুলিতে আচ্ছাদিত সমস্ত commands মনে রাখা গুরুত্বপূর্ণ; তাছাড়া, এটা জানা সমান গুরুত্বপূর্ণ <code>/?</code> একটি সাহায্য পৃষ্ঠা প্রদর্শন করতে বেশিরভাগ commands এর সাথে ব্যবহার করা যেতে পারে।</p><p>এই ঘরে, আমরা command ব্যবহার করেছি <code>more</code> দুটি উপায়ে:</p><ul><li>প্রদর্শন পাঠ্য files: <code>more file.txt</code></li><li>পাইপ দীর্ঘ output এটি পৃষ্ঠা দ্বারা পৃষ্ঠা দেখতে: <code>some_command | more</code></li></ul><p>এই জ্ঞানের সাথে সজ্জিত, আমরা এখন জানি কিভাবে একটি নতুন command-এর সাহায্য পৃষ্ঠা প্রদর্শন করতে হয় এবং কিভাবে দীর্ঘ output এক পৃষ্ঠায় প্রদর্শন করতে হয়।</p><p>এখানে এই রুম থেকে commands এর একটি চিট শীট রয়েছে: <code>ver</code> এবং <code>systeminfo</code> (system বিস্তারিত), <code>ipconfig /all</code>, <code>ping</code>, <code>tracert</code>, <code>nslookup</code>, <code>netstat -abon</code> (network), <code>cd</code>, <code>dir</code>, <code>tree</code>, <code>mkdir</code>, <code>rmdir</code>, <code>type</code>, <code>more</code>, <code>copy</code>, <code>move</code>, <code>del</code> (files), <code>tasklist</code> এবং <code>taskkill</code> (processes), এবং <code>shutdown /r</code>, <code>/s</code>, <code>/a</code> (শক্তি)। আরও একটি কৌশল: একটি ছোট পাঠ্য file তৈরি করতে, চালান <code>echo Hello &gt; hello.txt</code>, তারপর এটি দিয়ে আবার পড়ুন <code>type hello.txt</code>.</p><p>এখন যেহেতু আপনি Windows command line জানেন, এটিতে যাওয়ার সময় এসেছে <a href="#">Windows PowerShell</a> রুম</p></div>
