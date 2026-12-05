# FlareVM: সরঞ্জামের অস্ত্রাগার

## ভূমিকা

<div><p><b>FlareVM</b>, অথবা "<b>Forensics, লজিক অ্যানালাইসিস এবং রিভার্স ইঞ্জিনিয়ারিং</b>," বিপরীত প্রকৌশলী, malware বিশ্লেষক, incident উত্তরদাতা, ফরেনসিক তদন্তকারী, এবং penetration testers এর নির্দিষ্ট চাহিদা মেটাতে অনন্যভাবে ডিজাইন করা বিশেষ সরঞ্জামগুলির একটি ব্যাপক এবং যত্ন সহকারে সংকলিত সংগ্রহ হিসাবে দাঁড়িয়েছে৷ এই টুলকিটটি, ফায়ারআই-এর FLARE টিম দ্বারা দক্ষতার সাথে তৈরি করা হয়েছে, এটি ডিজিটাল রহস্য উন্মোচন করতে, malware আচরণের অন্তর্দৃষ্টি অর্জন করতে এবং এক্সিকিউটেবলের মধ্যে জটিল বিশদ বিবরণ খুঁজে বের করতে একটি শক্তিশালী সহায়তা। </p><br/><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/6rM2m-bfkEydmVPsYr9kFA/embed"></iframe></p><h2>শেখার উদ্দেশ্য</h2><ul><li>FlareVM-এর ভিতরে টুলগুলি অন্বেষণ করুন।</li><li>সম্ভাব্য দূষিত processes কার্যকরভাবে বিশ্লেষণ করতে সরঞ্জামগুলি কীভাবে ব্যবহার করবেন তা শিখুন৷</li><li><span>দূষিত নথি এবং বাইনারিগুলির স্ট্যাটিক বিশ্লেষণের জন্য ব্যবহৃত সরঞ্জামগুলির সাথে পরিচিত হন।</span><br/></li></ul><h2>রুম পূর্বশর্ত</h2><p>এই রুমটি আশা করে যে আপনি Windows এবং processes সম্পর্কিত বিভিন্ন প্রযুক্তিগত পদের সাথে পরিচিত। আপনি যদি এসবের সাথে অপরিচিত হন 
শর্তাবলী, যোগদান বিবেচনা করুন <a href="#">প্রি Security</a> path.</p><h2>VM অ্যাক্সেস</h2><p>এই টুলটিতে আপনার হাত পেতে প্রথমে বেশ দুঃসাধ্য হতে পারে, কারণ এটি স্ক্র্যাচ থেকে শুরু করে তৈরি করতে অনেক সময় লাগে এবং ইনস্টলেশনে কয়েক ঘন্টা সময় লাগবে! সৌভাগ্যক্রমে, আমরা ইতিমধ্যে এই ঘরে এই মেশিনটি অন্তর্ভুক্ত করেছি। </p><p>এ ক্লিক করুন <b>ল্যাব মেশিন চালু করুন</b> button নীচে। এটি FlareVM-এ একটি উদাহরণ শুরু করা উচিত।</p>


আমরা t এর ভিতরে টুলটি ব্যবহার করব<span>তিনি এই কাজের সাথে সংযুক্ত মেশিন. </span><span>মেশিনটি স্প্লিট-স্ক্রিন ভিউতে শুরু হবে। আপনি যদি R এর মাধ্যমে মেশিন অ্যাক্সেস করতে চান</span><span>ইমোট Desktop (</span><span class="glossary-term">RDP</span><span>), y</span><span>আপনি নীচের নিম্নলিখিত credentials ব্যবহার করতে পারেন৷</span><p></p><p></p><div><img alt="CyberLab credentials." src="https://cdn-images.tryhackme.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/0cbfa0d0f3a7f16cefa9fddd04b6de8d.png"/><span><div class="table-scroll-wrapper"><table><tbody><tr><td><b>Username </b></td><td>Administrator</td></tr><tr><td><b>Password </b></td><td>letmein123!</td></tr><tr><td><b>IP Address </b></td><td>MACHINE_IP</td></tr></tbody></table></div></span></div><p></p><p></p><p><br/></p><p>এই ঘরে আমরা যে সমস্ত files ব্যবহার করব সেগুলিই এখানে অবস্থিত <strong>C:\Users\Administrator\Desktop\নমুনা</strong> folder.</p><p><b>দাবিত্যাগ</b>: এই রুমের সাথে সংযুক্ত FlareVM মেশিনে ব্যবহারিক অনুশীলনের অংশ হিসাবে ক্ষতিকারক নমুনা files রয়েছে এবং এতে ইন্টারনেট অ্যাক্সেস নেই৷ এই files ডাউনলোড করা, চালানো উচিত নয় (FlareVM মেশিনের বাইরে), বা কোনো পরিস্থিতিতে বিতরণ করা উচিত নয়। এটি করা আপনার system বা network সম্ভাব্য ক্ষতি করতে পারে৷ সর্বদা এই ধরনের files শুধুমাত্র বিচ্ছিন্ন, নিয়ন্ত্রিত এবং নিরাপদ পরিবেশে পরিচালনা করুন।</p></div>

## সরঞ্জামের অস্ত্রাগার

<div><p>এই কাজটিতে, আমরা আপনাকে FlareVM-এর ভিতরে থাকা সরঞ্জামগুলির সাথে পরিচয় করিয়ে দেব। এটা <span>অনেক বিশেষায়িত forensics, incident response, এবং malware তদন্ত টুল রয়েছে।</span></p><p>নীচে তাদের বিভাগ দ্বারা গোষ্ঠীভুক্ত টুল আছে. </p><h2>রিভার্স ইঞ্জিনিয়ারিং &amp; ডিবাগিং</h2><p>রিভার্স ইঞ্জিনিয়ারিং হল একটি ধাঁধাকে পিছনের দিকে সমাধান করার মতো: আপনি একটি সমাপ্ত পণ্য আলাদা করে নিন এটি কীভাবে কাজ করে তা বোঝার জন্য। ডিবাগিং হল ত্রুটিগুলি সনাক্ত করা, সেগুলি কেন হয় তা বোঝা এবং সেগুলি প্রতিরোধ করতে code সংশোধন করা৷</p><ul><li><strong>গিদ্রা</strong> - NSA- উন্মুক্ত-source রিভার্স ইঞ্জিনিয়ারিং স্যুট তৈরি।<br/></li><li><strong>x64dbg</strong> - x64 এবং x32 ফর্ম্যাটে বাইনারিগুলির জন্য ওপেন-source ডিবাগার৷<br/></li><li><strong>অলিডিবিজি</strong> - সমাবেশ স্তরে বিপরীত প্রকৌশলের জন্য ডিবাগার।<br/></li><li><strong>রাডারে2</strong> - বিপরীত প্রকৌশলের জন্য একটি পরিশীলিত খোলা-source platform।</li><li><strong>বাইনারি নিনজা</strong> - বাইনারিগুলিকে বিচ্ছিন্ন এবং ডিকম্পাইল করার জন্য একটি টুল।<br/></li><li><strong>পিইআইডি</strong> - প্যাকার, ক্রিপ্টর এবং কম্পাইলার সনাক্তকরণ টুল।</li></ul><h2>Disassemblers &amp; ডিকম্পাইলার</h2><p>malware বিশ্লেষণে বিচ্ছিন্নকারী এবং ডিকম্পাইলারগুলি গুরুত্বপূর্ণ সরঞ্জাম। তারা বিশ্লেষকদের ক্ষতিকারক software এর আচরণ, যুক্তি এবং নিয়ন্ত্রণ প্রবাহ বুঝতে সাহায্য করে এটিকে আরও বোধগম্য বিন্যাসে ভেঙে দেয়। নীচে উল্লিখিত সরঞ্জামগুলি সাধারণত এই বিভাগে ব্যবহৃত হয়।</p><ul><li><strong>CFF এক্সপ্লোরার</strong> - একটি PE সম্পাদক পোর্টেবল এক্সিকিউটেবল (PE) files বিশ্লেষণ এবং সম্পাদনা করার জন্য ডিজাইন করা হয়েছে।</li><li><strong>হপার ডিসসেম্বলার</strong> - একটি ডিবাগার, ডিসসেম্বলার এবং ডিকম্পাইলার।</li><li><strong>RetDec</strong> - code মেশিনের জন্য ওপেন-source ডিকম্পাইলার।</li></ul><h2>স্ট্যাটিক &amp; ডায়নামিক বিশ্লেষণ</h2><p>cyber security-এ malware পরীক্ষা করার জন্য স্ট্যাটিক এবং ডাইনামিক বিশ্লেষণ হল দুটি গুরুত্বপূর্ণ পদ্ধতি। স্থির বিশ্লেষণে code নির্বাহ না করে পরিদর্শন করা জড়িত, যখন গতিশীল বিশ্লেষণে এটি চলার সাথে সাথে এর আচরণ পর্যবেক্ষণ করা জড়িত। নীচে উল্লিখিত সরঞ্জামগুলি সাধারণত এই বিভাগে ব্যবহৃত হয়।</p><ul><li><strong>Process Hacker</strong> - পরিশীলিত মেমরি সম্পাদক এবং process প্রহরী।</li><li><strong>পিইভিউ</strong> - বিশ্লেষণের জন্য একটি পোর্টেবল এক্সিকিউটেবল (PE) file ভিউয়ার।</li><li><strong>নির্ভরতা ওয়াকার</strong> - একটি এক্সিকিউটেবল এর DLL নির্ভরতা প্রদর্শনের জন্য একটি টুল।</li><li><strong>DIE (এটি সহজে সনাক্ত করুন)</strong> - একটি প্যাকার, কম্পাইলার এবং ক্রিপ্টর সনাক্তকরণ টুল।</li></ul><h2>Forensics &amp; Incident Response</h2><p>ডিজিটাল Forensics কম্পিউটার, networks, এবং স্টোরেজ ডিভাইসের মতো বিভিন্ন উত্স থেকে ডিজিটাল প্রমাণ সংগ্রহ, বিশ্লেষণ এবং সংরক্ষণ জড়িত। একই সময়ে, Incident Response সাইবার আক্রমণ থেকে সনাক্তকরণ, নিয়ন্ত্রণ, নির্মূল এবং recovery উপর ফোকাস করে৷ নীচে উল্লিখিত সরঞ্জামগুলি সাধারণত এই বিভাগে ব্যবহৃত হয়।</p><ul><li><strong>Volatility</strong> - RAM মেমরি forensics জন্য ডাম্প বিশ্লেষণ কাঠামো।</li><li><strong>Rekall</strong> - incident response-এ forensics মেমরির জন্য ফ্রেমওয়ার্ক।</li><li><strong>FTK ইমেজার</strong> - ফরেনসিক ব্যবহারের জন্য ডিস্ক চিত্র অধিগ্রহণ এবং বিশ্লেষণ সরঞ্জাম।</li></ul><h2>Network বিশ্লেষণ</h2><p> Network বিশ্লেষণে networks অধ্যয়ন এবং বিশ্লেষণ করার জন্য বিভিন্ন পদ্ধতি এবং কৌশল অন্তর্ভুক্ত রয়েছে যাতে প্যাটার্নগুলি উন্মোচন করা যায়, কর্মক্ষমতা অপ্টিমাইজ করা যায় এবং network এর অন্তর্নিহিত কাঠামো এবং আচরণ বোঝা যায়।</p><ul><li><strong>Wireshark</strong> - ট্রাফিক রেকর্ডিং এবং পরীক্ষার জন্য Network protocol বিশ্লেষক।<br/></li><li><strong>Nmap</strong> - একটি vulnerability সনাক্তকরণ এবং network ম্যাপিং টুল।<br/></li><li><strong>নেটক্যাট</strong> - এই সহায়ক টুলের সাহায্যে network সংযোগ জুড়ে ডেটা পড়ুন এবং লিখুন।</li></ul><h2>File বিশ্লেষণ</h2><p>File বিশ্লেষণ হল সম্ভাব্য security হুমকির জন্য files পরীক্ষা করতে এবং সঠিক file permissions নিশ্চিত করতে ব্যবহৃত একটি কৌশল।</p><ul><li><strong>ফাইল ইনসাইট</strong> - বাইনারি files অনুসন্ধান এবং সম্পাদনা করার জন্য একটি program৷</li><li><strong>হেক্স ফিয়েন্ড</strong> - হেক্স সম্পাদক যা হালকা এবং দ্রুত।</li><li><strong>HxD</strong> - বাইনারি file হেক্স এডিটর দিয়ে দেখা এবং সম্পাদনা করা।</li></ul><h2>Scripting &amp; অটোমেশন</h2><p>Scripting এবং অটোমেশন ব্যবহার জড়িত scripts যেমন PowerShell এবং Python পুনরাবৃত্তিমূলক কাজগুলি স্বয়ংক্রিয় করতে এবং processes, তাদের আরও দক্ষ করে তোলে এবং মানুষের ভুলের ঝুঁকি কম।</p><ul><li><strong>Python</strong> - প্রধানত Python মডিউল এবং সরঞ্জামগুলিতে অটোমেশন-কেন্দ্রিক৷</li><li><strong>PowerShell সাম্রাজ্য</strong> - PowerShell পোস্ট-শোষণের জন্য ফ্রেমওয়ার্ক।</li></ul><h2>Sysinternals স্যুট</h2><p>Sysinternals Suite হল IT পেশাদার এবং বিকাশকারীদের Windows সিস্টেমগুলি পরিচালনা, সমস্যা সমাধান এবং নির্ণয় করতে সাহায্য করার জন্য ডিজাইন করা উন্নত system ইউটিলিটিগুলির একটি সংগ্রহ৷</p><ul><li><strong>অটোরানস</strong> - system বুট-আপের সময় চালানোর জন্য কী এক্সিকিউটেবল কনফিগার করা হয়েছে তা দেখায়।</li><li><strong>Process এক্সপ্লোরার</strong> - processes চালানোর বিষয়ে তথ্য প্রদান করে।</li><li><strong>Process মনিটর</strong> -Monitors এবং logs রিয়েল-টাইম process/thread কার্যকলাপ।</li></ul><br/><p>আপনি কি সব বিভাগ চেক করেছেন? অনেক আছে, তাই না? উদ্বিগ্ন হবেন না, যেহেতু আমরা এখনই সেই সমস্ত সরঞ্জামগুলি মোকাবেলা করব না—এটি শেষ হতে কয়েক মাস সময় লাগতে পারে! আমরা আপনাকে বিভিন্ন উদ্দেশ্যে টুল দিয়ে ভরা একটি একক বাক্স রাখার ধারণাটি উপস্থাপন করতে চাই, যা আপনাকে নির্দিষ্ট কাজের জন্য সবচেয়ে ভালো কাজ করতে পারে তার একটি ধারণা দেয়।</p><p>পরবর্তী টাস্কে, আমরা তদন্তের জন্য ব্যবহৃত স্ট্যান্ডার্ড টুলস নিয়ে আলোচনা করব</p></div>

## তদন্তের জন্য সাধারণভাবে ব্যবহৃত টুলস: ওভারভিউ

<div><p>আসুন আমরা এই রুমে ফোকাস করব এমন সরঞ্জামগুলি পরীক্ষা করি। এই সরঞ্জামগুলি প্রাথমিক তদন্তের জন্য ব্যবহৃত মৌলিক। নীচের তালিকা দেখুন.</p><div class="table-scroll-wrapper"><table class="table table-bordered"><thead><tr><td><strong>টুল</strong></td><td><strong>অনুসন্ধানী মূল্য</strong></td></tr></thead><tbody><tr><td>প্রোকমন</td><td>system কার্যকলাপ ট্র্যাক করার জন্য একটি সহায়ক টুল, বিশেষ করে malware গবেষণা, সমস্যা সমাধান এবং ফরেনসিক তদন্ত সংক্রান্ত।</td></tr><tr><td>Process এক্সপ্লোরার</td><td>আপনাকে পিতা-মাতা-সন্তানের সম্পর্কের Process, DLL লোড করা এবং এর path দেখার অনুমতি দেয়৷</td></tr><tr><td>HxD</td><td>ক্ষতিকারক files হেক্স সম্পাদনার মাধ্যমে পরীক্ষা বা পরিবর্তন করা যেতে পারে।</td></tr><tr><td>Wireshark</td><td>অস্বাভাবিক কার্যকলাপের জন্য network ট্রাফিক পর্যবেক্ষণ এবং তদন্ত করা।</td></tr><tr><td>CFF এক্সপ্লোরার</td><td>integrity যাচাইকরণের জন্য file হ্যাশ তৈরি করতে পারে, system files-এর source প্রমাণীকরণ করতে পারে এবং তাদের বৈধতা যাচাই করতে পারে।</td></tr><tr><td>পেস্টুডিও</td><td>files চালানো ছাড়াই স্ট্যাটিক বিশ্লেষণ বা এক্সিকিউটেবল file বৈশিষ্ট্য অধ্যয়ন করা।</td></tr><tr><td>FLOSS</td><td>উন্নত স্ট্যাটিক বিশ্লেষণ কৌশল ব্যবহার করে malware প্রোগ্রামগুলি থেকে সমস্ত স্ট্রিং বের করে এবং ডি-অস্পষ্ট করে। </td></tr></tbody></table></div><br/><p> আপনি ফলো করতে পারেন এবং FlareVM-এ টুলগুলি এবং files খুলতে পারেন যখন আমরা এই টুলগুলির কয়েকটির ওভারভিউ নিয়ে আলোচনা করব।</p><br/><h2>Process মনিটর (প্রোকমন)</h2><p>একটি শক্তিশালী Windows টুল আপনার record সমস্যাগুলির জন্য আপনার system অ্যাপগুলির সাহায্য করার জন্য ডিজাইন করা হয়েছে৷ এটা আপনাকে অনুমতি দেয় <strong>record দেখুন, এবং রিয়েল-টাইমে system এবং Windows file কার্যকলাপের উপর নজর রাখুন</strong>. Process মনিটর এর জন্য সহায়ক <strong>system কার্যকলাপ ট্র্যাক করা, বিশেষ করে malware গবেষণা, সমস্যা সমাধান এবং ফরেনসিক তদন্ত সম্পর্কিত</strong>. এটি file system, registry, এবং thread/process কার্যকলাপে রিয়েল-টাইম ট্যাব রাখে।</p><p>তদন্তের জন্য এটিকে কীভাবে কার্যকরভাবে ব্যবহার করা যায় তা এখানে।</p><p><img alt="the image shows how to leverage the tool. Here, we filtered for the process lsass.exe to see information about it." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727302306550.png"/></p><p>এই অনুযায়ী log এন্ট্রি, স্থানীয় Security অথরিটি সাবসিস্টেম Service (LSASS- সম্পর্কিত process lsass.exe সফলভাবে একটি পড়া হয়েছে file. LSASS হ্যান্ডেল authentication এবং ঘন ঘন গুরুত্বপূর্ণ সঙ্গে যোগাযোগ system files যেমন lsasrv.dll (স্থানীয় Security কর্তৃপক্ষ Server Service).</p><p>যদিও এটি একটি প্রমিত system process, LSASS credential ডাম্পিং আক্রমণের লক্ষ্য হতে পারে যদি আপনি ক্ষতিকারক কার্যকলাপের ইঙ্গিতগুলির জন্য logs পরীক্ষা করেন৷ Mimikatz এবং অন্যান্য সরঞ্জামগুলি প্রায়শই LSASS মেমরি অ্যাক্সেস করার চেষ্টা করে। এই পরিস্থিতিতে, আপনার LSASS সম্পর্কিত কোনও অতিরিক্ত সন্দেহজনক কার্যকলাপ যেমন অদ্ভুত অ্যাক্সেস প্যাটার্ন বা processes lsass.exe-এ পড়া বা লেখার জন্য নজর রাখা উচিত।</p><p>চিন্তা করবেন না—উপরের নমুনা কোনো malware চিহ্ন দেখায় না!</p><br/><h2>Process এক্সপ্লোরার (Procexp)</h2><p>Process এক্সপ্লোরার আপনার কম্পিউটারে চলমান সক্রিয় processes সম্পর্কে গভীর অন্তর্দৃষ্টি প্রদান করে৷ এটি আপনাকে আপনার system-এর অভ্যন্তরীণ কার্যপ্রণালীগুলিকে খুঁজে বের করার অনুমতি দেয়, বর্তমানে চলমান processes এবং তাদের লিঙ্কযুক্ত user accounts এর একটি বিস্তৃত তালিকা প্রদান করে৷ program কোন নির্দিষ্ট file বা folder অ্যাক্সেস করছে সে সম্পর্কে আপনি যদি কখনও কৌতূহলী হয়ে থাকেন, Process এক্সপ্লোরার আমাদের সেই তথ্য সরবরাহ করতে পারে।</p><p><img alt="The image shows the process and it's parent. We can validate the process ID and other information of the process here" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727171765939.png"/></p><p>আপনি উপরের ছবিটি থেকে দেখতে পাচ্ছেন, CFF এক্সপ্লোরার অ্যাপটি খোলা আছে। ব্যবহার করে <b>Process এক্সপ্লোরার(procexp), </b>অবস্থিত desktop, আমরা চিহ্নিত process এবং তার পিতামাতা process. আমরা অন্য কি নিরীক্ষণ করতে চান যখন এটি সাধারণত বেশ দরকারী processes উদ্ভূত হচ্ছে, যেমন একটি Word নথি থেকে, একটি LNK file, বা এমনকি একটি ISO file, হিসাবে threat অভিনেতা সাধারণত এই অপব্যবহার.</p><br/><h2>HxD</h2><p>HxD হল files, মেমরি এবং যেকোনো ক্ষমতার ড্রাইভ সম্পাদনা করার জন্য একটি দ্রুত এবং নমনীয় হেক্স সম্পাদক। এটি ফরেনসিক তদন্ত, ডেটা recovery, ডিবাগিং এবং বাইনারি ডেটার সঠিক ম্যানিপুলেশনে প্রয়োগ করা যেতে পারে। গুরুত্বপূর্ণ বৈশিষ্ট্যগুলির মধ্যে রয়েছে file এবং মেমরি বিষয়বস্তু দেখা, সম্পাদনা, অনুসন্ধান এবং হেক্স ডেটা তুলনা করা। টুলটি কিভাবে কাজ করে তা দেখা যাক।</p><p><img alt="The image shows the hex value of a file" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785692.png"/></p>

এই HxD হেক্স সম্পাদক স্ন্যাপশট বাইনারি file দেখায় <b>possible_medusa.txt</b>. বাম দিকের হেক্স ডেটা হেক্সাডেসিমেলে file এর বিষয়বস্তু নির্দেশ করে, এবং ASCII ব্যাখ্যা ডানদিকে প্রদর্শিত হয়৷ মজার ব্যাপার হল, file দিয়ে শুরু হয়<b> 4D 5A (লিটল এন্ডিয়ান)</b>, এটি নির্বাহযোগ্য নির্দেশ করে।<p></p><p>দ <b>ডেটা পরিদর্শক</b> ডানদিকে আপনাকে অনেকগুলি ডেটা প্রকারে (যেমন, পূর্ণসংখ্যা, ফ্লোট) তাদের মানগুলি প্রদর্শন করে পৃথক বাইটগুলি পরীক্ষা করার অনুমতি দেয়, আরও সহজ ডেটা মূল্যায়নের সুবিধা দেয়৷</p><p>একটি file-এর অপ্রসেসড হেক্সাডেসিমেল ডেটার গভীরভাবে পরীক্ষা করার অনুমতি দিয়ে, HxD file প্রকার, কাঠামো এবং সম্ভাব্য দুর্নীতি সনাক্ত করে তদন্তের সুবিধা দেয়৷ এর ডেটা ইন্সপেক্টর বৈশিষ্ট্যটি বিশেষ বাইট মানগুলির অন্তর্দৃষ্টি প্রদান করে সহায়তা করে।</p><br/><h2>CFF এক্সপ্লোরার</h2><p>এর সাহায্যে CFF এক্সপ্লোরার ব্যাপক file তথ্য, তদন্তকারীরা তৈরি করতে পারে file জন্য হ্যাশ integrity যাচাইকরণ, প্রমাণীকরণ source এর system files, এবং তাদের বৈধতা যাচাই করুন (যেমন, অস্বাভাবিক পরিবর্তনের সন্ধান করে)। বিশ্লেষণ করার সময় এটি জানা গুরুত্বপূর্ণ malware যেহেতু বিপজ্জনক code পরিবর্তিত মধ্যে লুকানো হতে পারে system files.</p><p><img alt="the image shows the information of the file when opened using the CFF explorer tool." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785706.png"/></p><p>দ <b>cryptominer.bin</b> file এর বিশদ বিবরণ নমুনায় প্রদর্শিত হয়৷ 23 সেপ্টেম্বর, 2024-এ, একটি 64-বিট
পোর্টেবল এক্সিকিউটেবল file তৈরি করা হয়েছে। file এর তথ্য এর হ্যাশ (SHA-1 এবং MD5) দ্বারা যাচাই করা যেতে পারে। তদন্তের সময়, এই টুলটি file তথ্য অনুসন্ধান নিশ্চিত করতে এবং সম্ভাব্য সমস্যাগুলি সনাক্ত করতে সহায়তা করে৷</p><br/><h2>Wireshark</h2><p>network ট্রাফিক বিশ্লেষণের ক্ষেত্রে, Wireshark হল একটি শক্তিশালী টুল যা তদন্তকারীরা সন্দেহজনক সংযোগগুলি খুঁজে বের করতে, protocols পরীক্ষা করতে এবং সম্ভাব্য আক্রমণ বা ডেটা অপসারণ করতে ব্যবহার করতে পারে। এই ক্ষেত্রে, TLSv1.2 একটি নিরাপদ, এনক্রিপ্ট করা সংযোগের পরামর্শ দেয় যা ক্ষতিকারক কার্যকলাপকে মুখোশ করতে পারে বা বৈধ ট্র্যাফিককে সুরক্ষিত করতে পারে।</p><p><img alt="the image shows the capabilities of wireshark such as capturing the network traffic. We can see here the source and destination IP and also the port and protocol used." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785704.png"/></p><p>এই শোতে protocol, source, গন্তব্য এবং অন্যান্য তথ্যের বিবরণ সহ packets ক্যাপচার করা হয়েছে। বেশিরভাগ packets দেখায় যে TLSv1.2 এবং TCP এনক্রিপ্ট করা ট্রান্সমিশনের জন্য ব্যবহার করা হচ্ছে। কাঁচা packet ডেটা ASCII এবং হেক্সাডেসিমেল আকারে দেখানো হয়েছে, একটি উল্লেখযোগ্য অংশ TLSv1.2 ব্যবহার করে এনক্রিপ্ট করা হয়েছে।</p><p>আপনি আমাদের Wireshark মডিউল পরীক্ষা করতে পারেন <a href="#">এখানে</a> আপনি যদি এই টুলের গভীরে খনন করতে চান।</p><br/><h2>পেস্টুডিও</h2><p>স্ট্যাটিক বিশ্লেষণ, বা files চালানো ছাড়াই এক্সিকিউটেবল file বৈশিষ্ট্য অধ্যয়ন করা, PEstudio দিয়ে করা হয়। এই বৈশিষ্ট্যটি বিভিন্ন পরিস্থিতিতে উপকারী। PEstudio একটি file সম্পর্কে users কে মৃত্যুদন্ড কার্যকর করার ঝুঁকিতে না রেখে বিভিন্ন ধরনের তথ্য অফার করে, যা সন্দেহজনক বা ক্ষতিকারক বলে মনে হয় এমন এক্সিকিউটেবল শনাক্ত করতে সাহায্য করে।</p><p>সুতরাং, এটা কিভাবে কাজ করে? চলুন নিচের ছবিটি দেখি।</p><p><img alt="this image shows information about the certain file that you wish to examine." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785666.png"/></p><p>এই উদাহরণটি একটি এক্সিকিউটেবল file, PSexec.exe ( <b>VM এ নয়; এই শুধুমাত্র একটি বিশুদ্ধ উদাহরণ</b>), PEstudio 9.22 ব্যবহার করে, একটি স্ট্যাটিক malware বিশ্লেষণ টুল। file-এর একটি দ্বৈত উদ্দেশ্য রয়েছে — system administrators-এর জন্য বৈধ কিন্তু রিমোট অ্যাক্সেসের জন্য হ্যাকারদের দ্বারা সম্ভাব্য শোষিত।</p><p>file এর <b>এনট্রপি মান 6.596</b> প্যাকিং বা encryption এর দূরবর্তী সুযোগ নির্দেশ করে, যা বিপজ্জনক software এর মতো। <b>সংস্করণ 2.34</b> এই 32-বিট কনসোল-ভিত্তিক application এটিকে দূরবর্তীভাবে প্রোগ্রামগুলি চালানোর অনুমতি দেয়, একটি বৈশিষ্ট্য যা আক্রমণের সময় পার্শ্ববর্তী স্থানান্তর করতে প্রায়শই ব্যবহৃত হয়। file ব্যবহার করে একত্রিত করা হয় <b>ভিজ্যুয়াল সি++ ৮</b>.</p><p>এর দ্বৈত-ব্যবহারের প্রকৃতি <strong>PsExec<strong>, সাধারণত বৈধ কিন্তু আপোষহীন পরিবেশে সন্দেহজনক, এর সাথে মিলিত <strong>নিম্ন থেকে মাঝারি সূচক</strong> এবং মাঝারি উচ্চ এনট্রপি, একটি system-এ তার উপস্থিতি তৈরি করে, বিশেষ করে যদি দূরবর্তী code এক্সিকিউশন প্রত্যাশিত না হয়। এর ব্যবহার <strong>শোষণ পরবর্তী পর্যায়</strong> এটি দূষিতভাবে অপব্যবহার করা হচ্ছে কিনা তা নির্ধারণ করতে আরও তদন্তের পরোয়ানা।</strong></strong></p><br/><h2>FLOSS</h2><p>উন্নত স্ট্যাটিক বিশ্লেষণ কৌশল ব্যবহার করে, FLARE অস্পষ্ট স্ট্রিং সমাধানকারী (FLOSS, পূর্বে FireEye Labs Obfuscated String Solver) স্বয়ংক্রিয়ভাবে থেকে সমস্ত স্ট্রিং বের করে এবং ডি-অস্পষ্ট করে malware প্রোগ্রাম লাইক strings.exe, এটি অজানা বাইনারিগুলির মৌলিক স্ট্যাটিক বিশ্লেষণকে উন্নত করতে পারে। FLOSS এছাড়াও আরো অন্তর্ভুক্ত Python scripts মধ্যে scriptএর directory, যা লোড করতে ব্যবহার করা যেতে পারে scriptএর output অন্যান্য প্রোগ্রাম যেমন IDA প্রো বা বাইনারি নিনজা।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-shell"><code class="language-shell">PS C:<span class="token punctuation">\</span>Users<span class="token punctuation">\</span>Administrator<span class="token punctuation">\</span>Desktop<span class="token punctuation">\</span>Sample <span class="token operator">&gt;</span> floss .<span class="token punctuation">\</span>cobaltstrike.exe
INFO: floss: extracting static strings
finding decoding <span class="token keyword">function</span> features: <span class="token number">100</span>%<span class="token operator">|</span>█████████████████████████████████████████████<span class="token operator">|</span><span class="token number">74</span>/74 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">0</span>&lt;</span>00:00, <span class="token number">2370.15</span> functions/s, skipped <span class="token number">0</span> library functions<span class="token punctuation">]</span>
INFO: floss.stackstrings: extracting stackstrings from <span class="token number">50</span> functions
extracting stackstrings: <span class="token number">100</span>%<span class="token operator">|</span>██████████████████████████████████████████████████████████████████████████████████████<span class="token operator">|</span><span class="token number">50</span>/50 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">0</span>&lt;</span>00:00, <span class="token number">128.00</span> functions/s<span class="token punctuation">]</span>
INFO: floss.tightstrings: extracting tightstrings from <span class="token number">4</span> functions<span class="token punctuation">..</span>.
extracting tightstrings from <span class="token keyword">function</span> 0x402e80: <span class="token number">100</span>%<span class="token operator">|</span>██████████████████████████████████████████████████████████████████<span class="token operator">|</span><span class="token number">4</span>/4 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">0</span>&lt;</span>00:00, <span class="token number">31.99</span> functions/s<span class="token punctuation">]</span>
INFO: floss.string_decoder: decoding strings
emulating <span class="token keyword">function</span> 0x402e80 <span class="token punctuation">(</span>call <span class="token number">1</span>/1<span class="token punctuation">)</span>: <span class="token number">100</span>%<span class="token operator">|</span>████████████████████████████████████████████████████████████████████████<span class="token operator">|</span><span class="token number">21</span>/21 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">9</span>&lt;</span>00:00,  <span class="token number">2.21</span> functions/s<span class="token punctuation">]</span>
INFO: floss: finished execution after <span class="token number">265.61</span> seconds
INFO: floss: rendering results </code></pre></div></div><details><summary><b>ফলাফল দেখুন</b></summary><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">FLARE FLOSS RESULTS <span class="token punctuation">(</span>version v3<span class="token punctuation">.</span>1<span class="token punctuation">.</span>0-0-gdb9af41<span class="token punctuation">)</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span><span class="token punctuation">|</span> file path              <span class="token punctuation">|</span> cobaltstrike<span class="token punctuation">.</span>exe                                                                   <span class="token punctuation">|</span><span class="token punctuation">|</span> identified language    <span class="token punctuation">|</span> unknown                                                                            <span class="token punctuation">|</span><span class="token punctuation">|</span> extracted strings      <span class="token punctuation">|</span><span class="token punctuation">|</span><span class="token punctuation">|</span>  static strings        <span class="token punctuation">|</span> 189 <span class="token punctuation">(</span>2050 characters<span class="token punctuation">)</span><span class="token punctuation">|</span><span class="token punctuation">|</span>   language strings     <span class="token punctuation">|</span>   0 <span class="token punctuation">(</span>   0 characters<span class="token punctuation">)</span><span class="token punctuation">|</span><span class="token punctuation">|</span>  stack strings         <span class="token punctuation">|</span> 0                                                                                  <span class="token punctuation">|</span><span class="token punctuation">|</span>  tight strings         <span class="token punctuation">|</span> 0                                                                                  <span class="token punctuation">|</span><span class="token punctuation">|</span>  decoded strings       <span class="token punctuation">|</span> 0                                                                                  <span class="token punctuation">|</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span>


 ────────────────────────────
  FLOSS STATIC STRINGS <span class="token punctuation">(</span>189<span class="token punctuation">)</span>
 ────────────────────────────

<span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">-</span><span class="token operator">+</span><span class="token punctuation">|</span> FLOSS STATIC STRINGS: ASCII <span class="token punctuation">(</span>188<span class="token punctuation">)</span><span class="token punctuation">|</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">-</span><span class="token operator">+</span><span class="token operator">!</span>This program cannot be run in DOS mode<span class="token punctuation">.</span><span class="token punctuation">.</span>text
P`<span class="token punctuation">.</span><span class="token keyword">data</span><span class="token punctuation">.</span>rdata
P@<span class="token punctuation">.</span>pdata
0@<span class="token punctuation">.</span>xdata
0@<span class="token punctuation">.</span>bss
<span class="token punctuation">.</span>idata
<span class="token punctuation">.</span>CRT
<span class="token punctuation">.</span>tls
ffffff<span class="token punctuation">.</span>
ATUWVSH
T$ E
t6H9
<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\
ATUWVSH
L$ &lt; H
@<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\
UWVSH
L<span class="token variable">$LA</span>
X<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>
UWVSH
L<span class="token variable">$LA</span>
X<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>
D<span class="token variable">$P</span>\
D<span class="token variable">$He</span>
D$@p
D<span class="token variable">$8i</span>
D<span class="token variable">$0p</span>
D$<span class="token punctuation">(</span>\
D$ <span class="token punctuation">.</span>
T<span class="token variable">$XH</span>
fff<span class="token punctuation">.</span>
D$ tv
D$<span class="token punctuation">(</span>H
T$ H
L$ H
L$<span class="token punctuation">(</span>H
ATUWVSH
 <span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\
ffff<span class="token punctuation">.</span>
CCG
8<span class="token punctuation">[</span>^H
T$<span class="token punctuation">(</span>H
\<span class="token variable">$8H</span>
L$ H
ATUWVSH
d<span class="token variable">$0H</span>
l$<span class="token punctuation">(</span>H
@<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\
D<span class="token variable">$XH</span>
T<span class="token variable">$XL</span>
D$`L
L<span class="token variable">$hH</span>
ffffff<span class="token punctuation">.</span>
AUATUWVSH
<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\A<span class="token punctuation">]</span>
T<span class="token variable">$PH</span>
T$ H
<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\A<span class="token punctuation">]</span>
T<span class="token variable">$hH</span>
L<span class="token variable">$PM</span>
T<span class="token variable">$8H</span>
L$ H
T<span class="token variable">$8L</span><span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\A<span class="token punctuation">]</span>
ATWVSH
<span class="token punctuation">[</span>^_A\<span class="token punctuation">]</span>
D$ H
tXw!
9MZt
HcQ&lt;H
HcA&lt;H
WVSH
tWHc
 <span class="token punctuation">[</span>^_
 <span class="token punctuation">[</span>^_
tPHc
B' t\tH
ffff<span class="token punctuation">.</span>
UWVSH
tSHc
<span class="token punctuation">(</span><span class="token punctuation">[</span>^_<span class="token punctuation">]</span><span class="token punctuation">(</span><span class="token punctuation">[</span>^_<span class="token punctuation">]</span>
ATUWVSH
@<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\
L3d<span class="token variable">$0H</span>
@<span class="token punctuation">[</span>^_<span class="token punctuation">]</span>A\
D<span class="token variable">$0H</span>
D$<span class="token punctuation">(</span>H
UWVSH
<span class="token punctuation">(</span><span class="token punctuation">[</span>^_<span class="token punctuation">]</span>H
UWVSH
<span class="token punctuation">(</span><span class="token punctuation">[</span>^_<span class="token punctuation">]</span><span class="token punctuation">(</span><span class="token punctuation">[</span>^_<span class="token punctuation">]</span>
QPH=
mNAj
<span class="token operator">+</span>5:
mNAj
=E<span class="token punctuation">,</span>z
mUDj
mN<span class="token punctuation">[</span>3\
z<span class="token punctuation">(</span>8<span class="token punctuation">(</span>
R^~4
?\t<span class="token punctuation">{</span>\
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAp
_set_invalid_parameter_handler
<span class="token operator">%</span>c%c%c%c%c%c%c%c%cMSSE-<span class="token operator">%</span>d-server
<span class="token punctuation">.</span>pdata
Argument domain error <span class="token punctuation">(</span>DOMAIN<span class="token punctuation">)</span>
Argument singularity <span class="token punctuation">(</span>SIGN<span class="token punctuation">)</span>
Overflow range error <span class="token punctuation">(</span>OVERFLOW<span class="token punctuation">)</span>
Partial loss of significance <span class="token punctuation">(</span>PLOSS<span class="token punctuation">)</span>
Total loss of significance <span class="token punctuation">(</span>TLOSS<span class="token punctuation">)</span>
The result is too small to be represented <span class="token punctuation">(</span>UNDERFLOW<span class="token punctuation">)</span>
Unknown error
_matherr<span class="token punctuation">(</span><span class="token punctuation">)</span>: <span class="token operator">%</span>s in <span class="token operator">%</span>s<span class="token punctuation">(</span><span class="token operator">%</span>g<span class="token punctuation">,</span><span class="token operator">%</span>g<span class="token punctuation">)</span><span class="token punctuation">(</span>retval=<span class="token operator">%</span>g<span class="token punctuation">)</span>
Mingw-w64 runtime failure:
Address <span class="token operator">%</span>p has no image-section
  VirtualQuery failed <span class="token keyword">for</span><span class="token operator">%</span>d bytes at address <span class="token operator">%</span>p
  VirtualProtect failed with code 0x%x
  Unknown pseudo relocation protocol version <span class="token operator">%</span>d<span class="token punctuation">.</span>
  Unknown pseudo relocation bit size <span class="token operator">%</span>d<span class="token punctuation">.</span>
CloseHandle
ConnectNamedPipe
CreateFileA
CreateNamedPipeA
CreateThread
DeleteCriticalSection
EnterCriticalSection
GetCurrentProcess
GetCurrentProcessId
GetCurrentThreadId
GetLastError
GetModuleHandleA
GetProcAddress
GetStartupInfoA
GetSystemTimeAsFileTime
GetTickCount
InitializeCriticalSection
LeaveCriticalSection
LoadLibraryW
QueryPerformanceCounter
ReadFile
RtlAddFunctionTable
RtlCaptureContext
RtlLookupFunctionEntry
RtlVirtualUnwind
SetUnhandledExceptionFilter
<span class="token function">Sleep</span>
TerminateProcess
TlsGetValue
UnhandledExceptionFilter
VirtualAlloc
VirtualProtect
VirtualQuery
WriteFile
__C_specific_handler
__dllonexit
__getmainargs
__initenv
__iob_func
__lconv_init
__set_app_type
__setusermatherr
_acmdln
_cexit
_initterm
_onexit
abort
<span class="token keyword">exit</span>
fprintf
free
fwrite
malloc
memcpy
signal
sprintf
strlen
strncmp
vfprintf
KERNEL32<span class="token punctuation">.</span>dll
msvcrt<span class="token punctuation">.</span>dll


<span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span><span class="token punctuation">|</span> FLOSS STATIC STRINGS: UTF-16LE <span class="token punctuation">(</span>1<span class="token punctuation">)</span><span class="token punctuation">|</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span>

msvcrt<span class="token punctuation">.</span>dll


 ─────────────────────────
  FLOSS STACK STRINGS <span class="token punctuation">(</span>0<span class="token punctuation">)</span>
 ─────────────────────────



 ─────────────────────────
  FLOSS TIGHT STRINGS <span class="token punctuation">(</span>0<span class="token punctuation">)</span>
 ─────────────────────────



 ───────────────────────────
  FLOSS DECODED STRINGS <span class="token punctuation">(</span>0<span class="token punctuation">)</span>
 ───────────────────────────</code></pre></div></div></details><p>উপরের উদাহরণে, FLOSS
নিষ্কাশিত <b>189টি স্ট্যাটিক স্ট্রিং</b> বাইনারি থেকে, যাতে হার্ডকোড থাকতে পারে
তথ্য যেমন file <b>পথ</b>, <b>ইউআরএল </b>(সম্ভবত command-এবং-নিয়ন্ত্রণ servers এর জন্য),
<b>IP ঠিকানা</b>, <b>API কল</b>, <b>ত্রুটি বার্তা</b>, <b>registry, encryption কীগুলি</b>, এবং <b>configuration ডেটা</b>. যাইহোক, কোন ডিকোড করা স্ট্রিং চিহ্নিত করা হয়নি, পরামর্শ দেয়
যে FLOSS গতিশীলভাবে তৈরি বা অস্পষ্ট স্ট্রিং সনাক্ত বা ডিকোড করেনি
এই বিশ্লেষণের সময়। Malware ঘন ঘন তার গোপন করার জন্য অস্পষ্ট স্ট্রিং ব্যবহার করে
দূষিত আচরণ।</p></div>

## ক্ষতিকারক Files বিশ্লেষণ করা হচ্ছে!

<div><p>এই কাজে, আমরা আমাদের হাত নোংরা করব। এর ডান মধ্যে ডুব দেওয়া যাক!</p><p> আমাদের ফ্লেয়ার ল্যাব মেশিনের সরঞ্জামগুলি ব্যবহার করে, আমরা বিভিন্ন এক্সিকিউটেবল বিশ্লেষণ করব, সেগুলি চালাব এবং দেখব এটি একটি নির্দিষ্ট মেশিনে কী করে!</p><p>একটি সন্দেহজনক <b>windows.exe</b> file একটি user ডাউনলোড করেছে 09/24/2024 তারিখে 3:43 AM। এই download একটি সম্ভাব্য threat হিসাবে পতাকাঙ্কিত ছিল। monitoring টিম আপনাকে একটি email পাঠিয়েছে এবং এটির বিশ্লেষণ করার জন্য অনুরোধ করেছে। তারা আপনাকে file পাঠিয়েছে, যা এখন রয়েছে৷ <b>C:\Users\Administrator\Desktop\নমুনা</b> folder.</p><p><img alt=" this image shows the files that we are going to use in this task" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170544603.png"/></p><p>এই তদন্তের জন্য আমাদের প্রাথমিক পদ্ধতি হল বাইনারি থেকে প্রাথমিক তথ্য পেতে স্ট্যাটিক বিশ্লেষণ করা। </p><br/><h2>PEStudio ব্যবহার করে বিশ্লেষণ</h2><p>চলুন শুরু করা যাক PEStudio দিয়ে। এই টুল দিয়ে file খুলুন। আমরা এখানে কি তথ্য ব্যবহার করতে পারি?</p><img alt="this image shows static information about the windows.exe file when opened using PEStudio." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727174706257.png"/><p>কম্পিউটেড MD5 এর জন্য <code>9FDD4767DE5AEC8E577C1916ECC3E1D6</code> এবং SHA-1 <code>A1BC55A7931BFCD24651357829C460FD3DC4828F</code> হ্যাশ, যেমন প্রতিষ্ঠিত ডাটাবেস সঙ্গে তুলনা <a href="https://www.virustotal.com/gui/">VirusTotal</a> সুপারিশ করা হয় যদি কোন পরিচিত সনাক্তকরণ না থাকে তবে এটি একটি নতুন বা অনাবিষ্কৃত malware প্রচারাভিযানের একটি বড় সম্ভাবনা রয়েছে৷</p><p>যদিও file Windows Registry সম্পাদক (REGEDIT) এর সাথে সংযুক্ত বলে দাবি করে, যা আপনি এর উপর ভিত্তি করে দেখতে পারেন <b>বর্ণনা</b>, এটি সম্ভবত লোকেদের প্রতারণা করার এবং আবিষ্কার এড়াতে একটি প্রচেষ্টা।</p><p>বৈধ REGEDIT টুল সাধারণত পাওয়া যায় <strong>C:\Windows\System32</strong> directory
user এর download অবস্থানের পরিবর্তে।</p><p>আর কি?</p><p><img alt="this image shows more result when the file windows.exe was opened using PEStudio.&gt;&lt;/p&gt;

&lt;p&gt;If you look at the &lt;b&gt;version field&lt;/b&gt;, it can be said that the presence of Russian text (" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727175229441.png"/>Редактор реестра" - "Registry সম্পাদক", "অপারেশনাল সিস্টেম Microsoft® Windows®") মধ্যে fileএর metadata সন্দেহজনক, প্রাথমিকভাবে যদি user অথবা সংস্থাটি রাশিয়ান-ভাষী পরিবেশে কাজ করে না। এটি আমাদের প্রতিষ্ঠানের জন্য সম্ভাব্য গভীর প্রভাব ফেলতে পারে।</p><p>অনুপস্থিতি a <b>সমৃদ্ধ header</b>  নির্দেশ করে যে file সম্ভাব্যভাবে প্যাক করা হয়েছে বা
স্থির বিশ্লেষণ সরঞ্জাম দ্বারা সনাক্তকরণ এড়াতে অস্পষ্ট। এটি অত্যাধুনিক malware এর সাধারণ আচরণ যা এটির PE file এর সমালোচনামূলক বিভাগগুলি পরিবর্তন করে সনাক্তকরণ এড়াতে চেষ্টা করে।</p><p>দ<b> function </b>ট্যাব<b></b>তালিকা <b>API কল</b> যেটি file আমদানি করেছে৷ এটি IAT (আমদানি ঠিকানা Table) নামেও পরিচিত। কালোতালিকা ট্যাবে ক্লিক করার মাধ্যমে, PeStudio কালো তালিকাভুক্ত সমস্ত ফাংশনকে শীর্ষে নিয়ে API বাছাই করবে। এটি উপকারী কারণ এটি আমাদের বুঝতে সক্ষম করে যে malware একবার হোস্টের সাথে আপোস করলে কীভাবে আচরণ করতে পারে। নীচের চিত্রটি দেখায় যে API কী আমদানি করা হয়েছে৷</p><p><img alt=" this image shows the API calls that windows.exe uses" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727178234246.png"/></p><p>এখানে আমরা উল্লেখ্য যে গুরুত্বপূর্ণ ফাংশন আছে.</p><p><code>set_UseShellExecute</code>: এই function process-কে operating system-এর shell অন্য processes চালানোর জন্য ব্যবহার করতে দেয়। এটি প্রায়ই malware-এ দেখা যায় যা দূষিত ক্রিয়া সম্পাদন করতে অতিরিক্ত processes তৈরি করে।</p><p><code>CryptoStream, RijndaelManaged, CipherMode, CreateDecryptor</code>: এই APIগুলি নির্দেশ করে যে এক্সিকিউটেবল ক্রিপ্টোগ্রাফিক ফাংশন ব্যবহার করে, বিশেষ করে Rijndael (AES encryption)। Malware যোগাযোগ এনক্রিপ্ট করতে ক্রিপ্টোগ্রাফি ব্যবহার করতে পারে এবং files এমনকি ransomware কার্যকারিতা বাস্তবায়ন করতে পারে।</p><br/><h2>FLOSS ব্যবহার করে বিশ্লেষণ</h2><p>PowerShell খুলুন এবং directory যেখানে আমাদের file আছে সেখানে যান, যা হল <b>C:\Users\Administrator\Desktop\নমুনা</b>.
মনে রাখবেন PowerShell প্রম্পট প্রদর্শিত হওয়ার আগে এটি কিছু সময় নিতে পারে। command চালান <code>FLOSS.exe .\windows.exe &gt; windows.txt</code>. এটি টুলটি চালাবে <strong>floss.exe</strong> এবং output এটি একই directory-এ windows.txt নামক একটি file করে।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell"><span class="token function">PS</span> C:\Users\Administrator\Desktop\Sample &gt; FLOSS<span class="token punctuation">.</span>exe <span class="token punctuation">.</span>\windows<span class="token punctuation">.</span>exe &gt; windows<span class="token punctuation">.</span>txt
WARNING: floss: <span class="token punctuation">.</span>NET language-specific string extraction is not supported yet
WARNING: floss: FLOSS does NOT attempt to deobfuscate any strings <span class="token keyword">from</span><span class="token punctuation">.</span>NET binaries
INFO: floss: disabled string deobfuscation
INFO: floss: extracting static strings
INFO: floss: finished execution after 0<span class="token punctuation">.</span>34 seconds
INFO: floss: rendering results</code></pre></div></div><p>file খুলুন এবং যান <b>ফলাফলের নীচের অংশ।</b></p><p><img alt="this image shows  the result when you run the tool floss.exe and output it on a file." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727179931028.png"/></p><p>এগুলো কি পরিচিত নয়? এই ফাংশনগুলি আমরা আগে দেখেছি PEStudio টুল ব্যবহার করে!</p><h2>Process এক্সপ্লোরার এবং Process মনিটর দিয়ে বিশ্লেষণ করুন</h2><p>এই উদাহরণে, আমরা network এর file সংযোগ বিশ্লেষণ করব <b>cobaltstrike.exe </b>মধ্যে অবস্থিত <code>C:\Users\Administrator\Desktop\Sample</code>.</p><p>file কোনো সম্ভাব্য c2 server-এর সাথে network সংযোগ তৈরি করছে কিনা তা আমরা বের করার চেষ্টা করব।  চলুন শুরু করা যাক! file চালান <b>cobaltstrike.exe</b> এবং খোলা <b>Process এক্সপ্লোরার</b> desktop বা টাস্কবার থেকে। আপনি Windows অনুসন্ধান বারেও এটি অনুসন্ধান করতে পারেন৷ আপনি যদি ম্যানুয়ালি বাইনারি ক্লিক করেন <b>Explorer.exe</b> পিতামাতা হবে process, এবং cobaltstrike.exe হবে শিশু process৷ দেখা যাক সত্যিই তাই হয় কিনা।</p><img alt="this image shows the processes related to cobaltstrike.exe" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727191613610.png"/><p>এটা, আপনি উপরের স্ক্রিনশট থেকে দেখতে পারেন! মনে রাখবেন, এই তথ্যটি অত্যন্ত গুরুত্বপূর্ণ, কিন্তু এই process কোন network কানেক্টিভিটি তৈরি করছে কিনা এবং কোন গন্তব্যে তা নির্ধারণ করতে আমাদের লক্ষ্যের উপর ফোকাস করা যাক। দ <b>process ID হল 4756</b>. মনে রাখবেন Process ID আপনার মেশিন থেকে আলাদা হতে পারে। process-এ ডান ক্লিক করুন, নির্বাচন করুন <b>বৈশিষ্ট্য</b> এবং যান <b>TCP/IP</b> ট্যাব এটি যে গন্তব্যের সাথে সংযোগ করে এবং এটি যে রাজ্যটি পাঠায় তা নির্ধারণ করতে আমাদের সক্ষম হওয়া উচিত। </p><img alt="This image actually has a lot of information about the cobaltstrike.exe. We can see the properties of the file here. We focused on the TCP/IP tab as this contains information about network connectivity." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727191613592.png"/><p>সেখানে আমরা এটা আছে! অন্য নোটে, আমরা যখন বিশ্লেষণ করছি, তখন এটি যাচাই করা এবং সুনির্দিষ্ট হওয়া দরকার। অতএব, আমরা একটি একক টুলের উপর নির্ভর করব না। তথ্য সঠিক কিনা তা নির্ধারণ করতে আমরা অন্য টুল ব্যবহার করব। process বন্ধ করুন এবং এটি পুনরায় চালান। এই সময়, আমরা ব্যবহার করব <b>প্রোকমন</b> বা <b>প্রক্রিয়া মনিটর</b>. এটি desktop বা টাস্কবারেও অবস্থিত।</p><p>যখন আমরা Procmon খুলি, বাইনারি খোঁজা চ্যালেঞ্জিং কারণ এটি সমস্ত সক্রিয় processes তালিকাভুক্ত করবে। আমরা যা করতে যাচ্ছি তা হল ফিল্টার। নীচের ছবিটি icon ফিল্টারকে নির্দেশ করে৷ অথবা আপনি প্রেস করতে পারেন <b>CRTL + এল</b>.</p><p><img alt="this image shows how to use the filter for process monitor tool" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727192184037.png"/><br/></p><ul><li>এখন, এই ফিল্টারটি ব্যবহার করার জন্য বেশ কয়েকটি ধাপ জড়িত। এর মধ্যে রয়েছে:
<ol><li>নির্বাচন করুন <b>Process নাম
</b></li><li>নির্বাচন করুন <b>ধারণ করে</b></li><li>process এর সাথে সম্পর্কিত যেকোন শব্দ ধারণকারী যেকোন মান টাইপ করুন। এই ক্ষেত্রে, <b>কোবল্ট</b></li><li>ক্লিক করুন <b>অন্তর্ভুক্ত</b></li><li>এবং তারপর <b>যোগ করুন </b>এবং Apply এ ক্লিক করুন</li><li>আপনি শর্ত যোগ করা দেখতে সক্ষম হওয়া উচিত.</li></ol></li></ul><p><img alt="This image shows the steps you will use to filter the results of process monitor tool." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727193011175.png"/></p><p>এটি আমাদের আরও বিস্তারিত ফলাফল দিতে হবে।</p><p><img alt="this image shows a filtered result concerning the cobaltstrike.exe binary." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727193407393.png"/></p><br/><p>এটি নিশ্চিত করে যে বাইনারি প্রকৃতপক্ষে একটি অজানা IP address যা 47.120.46.210 এর সাথে একটি সংযোগ তৈরি করছে৷</p></div>

## উপসংহার

<div>এই রুমে, আমরা পরিচয় করিয়ে দিলাম <strong>FlareVM</strong>, অথবা "<strong>Forensics, লজিক অ্যানালাইসিস এবং রিভার্স ইঞ্জিনিয়ারিং</strong>", incident response, malware রিভার্স ইঞ্জিনিয়ারিং, এবং ফরেনসিক বিশ্লেষণের জন্য ডিজাইন করা একটি সম্পূর্ণ এবং কাস্টমাইজড পরিবেশ। আমরা ইনস্টল করা টুলগুলি পর্যালোচনা করেছি এবং তাদের উদ্দেশ্যের উপর ভিত্তি করে সেগুলিকে শ্রেণীবদ্ধ করেছি। তারপরে আমরা তদন্তের সময় ব্যাপকভাবে ব্যবহৃত কিছু মানক সরঞ্জাম নিয়ে আলোচনা করেছি যেমন, PEStudio, CFF এক্সপ্লোরার, Process মনিটর, এবং Process এক্সপ্লোরার হিসাবে শেষ পর্যন্ত, আমরা এই টুলগুলি ব্যবহার করে ক্ষতিকারক প্রোগ্রাম বা files বিশ্লেষণ করার অভিজ্ঞতা অর্জন করেছি।</div>
