# SQL মৌলিক বিষয়

## ভূমিকা

<div><h3><span>ভূমিকা</span></h3><p>Cyber security এটি একটি বিস্তৃত বিষয় যা বিস্তৃত বিষয়কে কভার করে, কিন্তু এর মধ্যে কয়েকটি ডাটাবেসের মতো সর্বব্যাপী। আপনি একটি সুরক্ষিত কাজ করছেন কিনা web application, একটি কাজ SOC এবং একটি ব্যবহার করে SIEM, কনফিগার করা হচ্ছে user authentication/access control, বা ব্যবহার করে malware বিশ্লেষণ/threat সনাক্তকরণ সরঞ্জাম (তালিকাটি চলে), আপনি কোনওভাবে ডাটাবেসের উপর নির্ভর করবেন। উদাহরণস্বরূপ, আক্রমণাত্মক দিকে security, এটি আমাদের আরও ভালভাবে বুঝতে সাহায্য করতে পারে SQL vulnerabilities, যেমন SQL ইনজেকশন, এবং তৈরি করুন queries যেটি আমাদেরকে টেম্পার করতে বা আপোসকৃত তথ্য পুনরুদ্ধার করতে সাহায্য করে service. অন্যদিকে, প্রতিরক্ষামূলক দিক থেকে, এটি আমাদের ডেটাবেসের মাধ্যমে নেভিগেট করতে এবং সন্দেহজনক কার্যকলাপ বা প্রাসঙ্গিক তথ্য খুঁজে পেতে সাহায্য করতে পারে; এটি আমাদের আরও ভালভাবে রক্ষা করতে সাহায্য করতে পারে service প্রয়োজনে বিধিনিষেধ প্রয়োগ করে।</p><p>যেহেতু ডাটাবেসগুলি সর্বব্যাপী, সেগুলি বোঝা গুরুত্বপূর্ণ এবং এই রুমটি সেই দিকে আপনার প্রথম পদক্ষেপ হবে৷ SQL এর সাথে আঁকড়ে ধরার আগে আমরা key শর্তাবলী, ধারণা এবং বিভিন্ন প্রকারগুলিকে কভার করে ডাটাবেসের মৌলিক বিষয়গুলির মধ্য দিয়ে যাব।</p><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/NEh_hgeO8UGEY0x-gLJYoQ/embed"></iframe></p><h3><span>রুম পূর্বশর্ত</span></h3><ul></ul><p><span>এই ঘরটি বিশেষভাবে নতুনদের জন্য লেখা হয়েছে। এই কারণে, users সামান্য থেকে কোন IT অভিজ্ঞতার সাথে আমাদের কোনো উপাদান আগে থেকে সম্পূর্ণ করার প্রয়োজন ছাড়াই এই রুমটি অনুসরণ করতে সক্ষম হবে। যাইহোক, থাকার </span><a href="#">Linux মৌলিক বিষয়</a><span> নিচে সহায়ক প্রমাণিত হবে.</span><br/></p><ul></ul><h3><span>শেখার উদ্দেশ্য</span></h3><ul><li>বুঝুন ডাটাবেস কি, সেইসাথে key শর্তাবলী এবং ধারণা</li><li>বিভিন্ন ধরনের ডাটাবেস বুঝুন </li><li>বুঝুন SQL কি</li><li>বুঝুন এবং SQL CRUD অপারেশন ব্যবহার করতে সক্ষম হন</li><li>বুঝুন এবং SQL ক্লজ অপারেশন ব্যবহার করতে সক্ষম হন</li><li>বুঝুন এবং SQL অপারেশন ব্যবহার করতে সক্ষম হন</li><li>বুঝুন এবং SQL অপারেটর ব্যবহার করতে সক্ষম হন</li><li>বুঝুন এবং SQL ফাংশন ব্যবহার করতে সক্ষম হন</li></ul></div>

## ডাটাবেস 101

<div><h2><span>ডাটাবেস প্রবর্তন</span></h2><p>ঠিক আছে, তাই আপনাকে বলা হয়েছে যে তারা কতটা গুরুত্বপূর্ণ। এখন, তারা প্রথম স্থানে কি তা বোঝার সময়। ভূমিকায় উল্লিখিত হিসাবে, ডাটাবেসগুলি এতই সর্বব্যাপী যে আপনি সম্ভবত সেগুলি ব্যবহার করা সিস্টেমগুলির সাথে যোগাযোগ করতে পারেন৷ ডাটাবেস হল কাঠামোগত তথ্য বা ডেটার একটি সংগঠিত সংগ্রহ যা সহজেই অ্যাক্সেসযোগ্য এবং ম্যানিপুলেট বা বিশ্লেষণ করা যায়। সেই ডেটা অনেক রূপ নিতে পারে, যেমন user authentication ডেটা (যেমন ব্যবহারকারীর নাম এবং passwords), যা একটিতে প্রমাণীকরণ করার সময় সংরক্ষিত এবং চেক করা হয় application বা সাইট (যেমন সাইবারল্যাব, উদাহরণস্বরূপ), user- সোশ্যাল মিডিয়াতে ডেটা তৈরি করা হয়েছে (যেমন ইনস্টাগ্রাম এবং ফেসবুক) যেখানে ডেটা যেমন user পোস্ট, মন্তব্য, লাইক ইত্যাদি সংগ্রহ এবং সংরক্ষণ করা হয়, সেইসাথে তথ্য যেমন দেখার ইতিহাস যা স্ট্রিমিং দ্বারা সংরক্ষণ করা হয় services যেমন Netflix এবং সুপারিশ তৈরি করতে ব্যবহৃত। </p><p>আমি নিশ্চিত যে আপনি পয়েন্টটি পেয়েছেন: ডাটাবেসগুলি ব্যাপকভাবে ব্যবহৃত হয় এবং এতে অনেকগুলি বিভিন্ন জিনিস থাকতে পারে। এটি শুধুমাত্র বিশাল আকারের ব্যবসা নয় যা ডাটাবেস ব্যবহার করে। ছোট আকারের ব্যবসা, সেট আপ করার সময়, তাদের ডেটা সঞ্চয় করার জন্য প্রায় অবশ্যই একটি database কনফিগার করতে হবে। ডাটাবেসের ধরণের কথা বলতে গিয়ে, এখন সেগুলি কী তা দেখে নেওয়া যাক।<br/></p><br/><h3><span>বিভিন্ন ধরনের ডাটাবেস</span></h3><p>এখন এটা বোধগম্য হয় যে কিছু অনেকের দ্বারা ব্যবহার করা হয় এবং (তুলনামূলকভাবে) এত দীর্ঘ যে সেখানে একাধিক ধরনের বাস্তবায়ন হবে। বেশ কয়েকটি ভিন্ন ধরণের ডেটাবেস তৈরি করা যেতে পারে, তবে এই পরিচায়ক কক্ষের জন্য, আমরা দুটি প্রাথমিক প্রকারের উপর ফোকাস করতে যাচ্ছি: <b>রিলেশনাল ডাটাবেস</b> (ওরফে SQL) বনাম <b>সম্পর্কহীন ডাটাবেস</b> (ওরফে NoSQL)। <br/></p><p><img alt="An illustration comparing relational and non-relational databases. On the left, a relational database is shown with structured tables, rows, and columns, connected by relationships between tables. On the right, a non-relational database is depicted with flexible, unstructured data stored in formats like key-value pairs, documents, or collections, with no defined relationships between data points. The relational database emphasizes structured organization and data relationships, while the non-relational database highlights flexibility and scalability for diverse data types." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727686858009.png"/></p><p><b>রিলেশনাল ডাটাবেস:</b> স্ট্রাকচার্ড ডেটা সঞ্চয় করুন, মানে এই database-এ ঢোকানো ডেটা একটি কাঠামো অনুসরণ করে। উদাহরণস্বরূপ, একটি user-এ সংগৃহীত ডেটাতে first_name, last_name, email_address, username এবং password থাকে। যখন একটি নতুন user যোগদান করে, তখন এই কাঠামো অনুসরণ করে database-এ একটি এন্ট্রি করা হয়৷ এই স্ট্রাকচার্ড ডেটা rows এবং columns একটি table-এ সংরক্ষণ করা হয়েছে (যার সবকটি শীঘ্রই কভার করা হবে); তারপরে দুটি বা ততোধিক টেবিলের মধ্যে সম্পর্ক তৈরি করা যেতে পারে (উদাহরণস্বরূপ, user এবং order_history), তাই রিলেশনাল ডেটাবেস শব্দটি।</p><p><b>সম্পর্কহীন ডাটাবেস: </b>উপরের উপায়ে ডেটা সংরক্ষণ করার পরিবর্তে, একটি নন-টেবুলার বিন্যাসে ডেটা সংরক্ষণ করুন। উদাহরণস্বরূপ, যদি নথিগুলি স্ক্যান করা হয়, যাতে বিভিন্ন প্রকার এবং পরিমাণে ডেটা থাকতে পারে এবং একটি database এ সংরক্ষণ করা হয় যা একটি নন-টেবুলার ফর্ম্যাটকে কল করে৷ এটি দেখতে কেমন হতে পারে তার একটি উদাহরণ এখানে রয়েছে: </p><p></p><div class="code-block-shell"><pre class="language-bash"><code class="language-bash"><span class="token punctuation">{</span>
    _id: ObjectId<span class="token punctuation">(</span><span class="token string">"4556712cd2b2397ce1b47661"</span><span class="token punctuation">)</span>,
    name: <span class="token punctuation">{</span> first: <span class="token string">"Thomas"</span>, last: <span class="token string">"Anderson"</span><span class="token punctuation">}</span>,
    date_of_birth: new Date<span class="token punctuation">(</span><span class="token string">'Sep 2, 1964'</span><span class="token punctuation">)</span>,
    occupation: <span class="token punctuation">[</span><span class="token string">"The One"</span><span class="token punctuation">]</span>,
    steps_taken <span class="token builtin class-name">:</span> NumberLong<span class="token punctuation">(</span><span class="token number">4738947387743977493</span><span class="token punctuation">)</span><span class="token punctuation">}</span></code></pre></div><p></p><p><font><span>database কি বেছে নেওয়া উচিত তার পরিপ্রেক্ষিতে, এটি সর্বদা সেই প্রসঙ্গে আসে যেখানে database ব্যবহার করা হবে। </span></font>রিলেশনাল ডেটাবেসগুলি প্রায়শই ব্যবহার করা হয় যখন সংরক্ষিত ডেটা নির্ভরযোগ্যভাবে একটি সামঞ্জস্যপূর্ণ বিন্যাসে প্রাপ্ত হয়, যেখানে নির্ভুলতা গুরুত্বপূর্ণ, যেমন ই-কমার্স লেনদেন প্রক্রিয়া করার সময়।<font><span> অপরদিকে, নন-রিলেশনাল ডাটাবেসগুলি আরও ভাল ব্যবহার করা হয় যখন প্রাপ্ত ডেটা তার বিন্যাসে ব্যাপকভাবে পরিবর্তিত হতে পারে তবে একই জায়গায় সংগ্রহ এবং সংগঠিত করা প্রয়োজন, যেমন সোশ্যাল মিডিয়া প্ল্যাটফর্মগুলি user-উত্পাদিত সামগ্রী সংগ্রহ করে।</span></font><br/></p><h3><span>টেবিল, Rows এবং Columns</span></h3><p>এখন যেহেতু আমরা দুটি প্রাথমিক ধরনের ডাটাবেস সংজ্ঞায়িত করেছি, আমরা রিলেশনাল ডাটাবেসের উপর ফোকাস করব। আমরা ব্যাখ্যা দিয়ে শুরু করব <b>টেবিল</b>, <b>rows</b>, এবং <b>columns</b>. একটি রিলেশনাল database-এ সংরক্ষিত সমস্ত ডেটা a তে সংরক্ষণ করা হবে <b>table</b>; উদাহরণস্বরূপ, একটি বইয়ের দোকানে স্টকে থাকা বইগুলির একটি সংগ্রহ "বই" নামে একটি table-এ সংরক্ষণ করা যেতে পারে। <br/></p><p><img alt="An illustration of a database table with rows and columns. The table has labeled columns at the top representing different data fields, such as 'ID', 'Name', and 'Published Date'. Each row below the headers contains data entries corresponding to these columns, forming individual records. The structure emphasizes how data is organized in a grid-like format, with each row representing a record and each column representing a specific attribute of the data." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727686918382.png"/></p><p>এই table তৈরি করার সময়, আপনাকে একটি বই record সংজ্ঞায়িত করার জন্য কী কী তথ্যের প্রয়োজন তা সংজ্ঞায়িত করতে হবে, উদাহরণস্বরূপ, “id”, “নাম” এবং “প্রকাশিত_তারিখ”। এই তাহলে আপনার হবে <b>columns</b>; যখন এই columns সংজ্ঞায়িত করা হচ্ছে, আপনি এটি কি ডেটা টাইপ নির্ধারণ করবেন column থাকা উচিত; যদি একটি ঢোকানোর চেষ্টা করা হয় record মধ্যে a database যেখানে ডেটা টাইপ মেলে না, এটি প্রত্যাখ্যান করা হয়। সংজ্ঞায়িত করা যেতে পারে যে ডেটা প্রকারগুলি কিসের উপর নির্ভর করে পরিবর্তিত হতে পারে database আপনি ব্যবহার করছেন, কিন্তু সকলের দ্বারা ব্যবহৃত মূল ডেটা টাইপগুলির মধ্যে রয়েছে স্ট্রিংস (শব্দ এবং অক্ষরের একটি সংগ্রহ), পূর্ণসংখ্যা (সংখ্যা), ভাসমান/দশমিক (দশমিক বিন্দু সহ সংখ্যা) এবং সময়/তারিখ। </p><p>একবার ক table দিয়ে তৈরি করা হয়েছে columns সংজ্ঞায়িত, প্রথম record মধ্যে ঢোকানো হবে database, উদাহরণস্বরূপ, একটি বই "Android Security "1" আইডি সহ অভ্যন্তরীণ এবং "2014-10-14" এর প্রকাশনার তারিখ। একবার ঢোকানো, এই record একটি হিসাবে প্রতিনিধিত্ব করা হবে <b>row</b>.</p><h3><span>প্রাথমিক এবং বিদেশী কী</span></h3><p>একবার একটি table সংজ্ঞায়িত করা হয়েছে এবং জনবহুল করা হয়েছে, আরও ডেটা সংরক্ষণের প্রয়োজন হতে পারে। উদাহরণস্বরূপ, আমরা "লেখক" নামে একটি table তৈরি করতে চাই যা দোকানে বিক্রি হওয়া বইগুলির লেখকদের সঞ্চয় করে৷ এখানে একটি সম্পর্কের একটি খুব স্পষ্ট উদাহরণ। একটি বই (বই table-এ সংরক্ষিত) একজন লেখক লিখেছেন (লেখক table-এ সংরক্ষিত)। যদি আমরা আমাদের গল্পের একটি বইয়ের জন্য query করতে চাই কিন্তু সেই বইটির লেখককেও ফেরত দিতে চাই, আমাদের ডেটা কোনওভাবে সম্পর্কিত হতে হবে; আমরা কী দিয়ে এটা করি। দুই ধরনের হয় <b>কী</b>:</p><p><img alt="An illustration comparing a Primary Key and a Foreign Key in database tables. On the left, a table is shown with a highlighted column labeled 'Primary Key,' which uniquely identifies each record in that table. On the right, another table is displayed with a highlighted column labeled 'Foreign Key,' which references the Primary Key from the first table. Arrows connect the Foreign Key to the Primary Key, emphasizing the relationship between the two tables, where the Foreign Key enforces referential integrity by linking related data across tables." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727686918373.png"/></p><p><b>প্রাথমিক কী</b>: একটি প্রাথমিক key একটি নির্দিষ্ট column-এ সংগৃহীত ডেটা অনন্য তা নিশ্চিত করতে ব্যবহৃত হয়৷ অর্থাৎ, table-এ সঞ্চিত প্রতিটি record শনাক্ত করার জন্য একটি উপায় থাকা দরকার, একটি মান সেই record-এর জন্য অনন্য এবং সেই table-এ অন্য কোনও record দ্বারা পুনরাবৃত্তি হয় না। একটি বিশ্ববিদ্যালয়ে ম্যাট্রিকুলেশন নম্বর সম্পর্কে চিন্তা করুন; এগুলি হল একটি ছাত্রকে বরাদ্দ করা নম্বর যাতে সেগুলি records-এ স্বতন্ত্রভাবে চিহ্নিত করা যায় (যেমন কখনও কখনও ছাত্রদের একই নাম থাকতে পারে)। একটি column প্রতিটি table একটি প্রাথমিক key হিসাবে নির্বাচন করতে হবে; আমাদের উদাহরণে, "আইডি" সবচেয়ে অর্থবহ হবে কারণ প্রতিটি বইয়ের জন্য একটি আইডি অনন্যভাবে তৈরি করা হয়েছে যেখানে, বইয়ের প্রকাশনার তারিখ একই হতে পারে বা (বিরল ক্ষেত্রে) বইয়ের শিরোনাম থাকতে পারে। মনে রাখবেন যে একটি table এ শুধুমাত্র একটি প্রাথমিক key column থাকতে পারে।</p><p><b>বিদেশী কী</b>: একটি বিদেশী key হল একটি table-এ একটি column (বা columns) যা database-এর মধ্যে অন্য table-এও বিদ্যমান, এবং তাই দুটির মধ্যে একটি লিঙ্ক প্রদান করে। আমাদের উদাহরণে, আমাদের "বই" table-এ একটি "author_id" field যোগ করার কথা ভাবুন; এটি তখন একটি বিদেশী key হিসাবে কাজ করবে কারণ আমাদের বই table-এর লেখক table লেখকের "আইডি" column এর সাথে মিলে যায়৷ বিদেশী কীগুলি রিলেশনাল ডাটাবেসে বিভিন্ন টেবিলের মধ্যে সম্পর্কের অনুমতি দেয়। মনে রাখবেন যে একটি table-এ একাধিক বিদেশী key column থাকতে পারে৷</p></div>

## SQL

<div><h2><span>SQL কি?</span></h2><p></p><p>এখন, এই সব তাত্ত্বিকভাবে মহান শোনাচ্ছে, কিন্তু বাস্তবে, কিভাবে ডাটাবেস কাজ করে? আপনি কিভাবে যান এবং আপনার প্রথম করতে হবে table এবং তথ্য দিয়ে এটি পপুলেট? আপনি কি ব্যবহার করবেন? ডাটাবেস সাধারণত একটি ব্যবহার করে নিয়ন্ত্রিত হয় Database ব্যবস্থাপনা System (DBMS) একটি হিসাবে পরিবেশন করা interface শেষের মধ্যে user এবং database, ক DBMS একটি software program যে অনুমতি দেয় users উদ্ধার করতে, update এবং সংরক্ষণ করা ডেটা পরিচালনা করুন। DBMS এর কিছু উদাহরণ অন্তর্ভুক্ত MySQL, MongoDB, ওরাকল Database এবং মারিয়া DB. </p><p><img alt="An illustration introducing SQL with databases. The image shows a central database icon connected to multiple tables, each with rows and columns representing data." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727687095405.png"/></p><p><span>user এবং database এর মধ্যে মিথস্ক্রিয়া SQL (স্ট্রাকচার্ড Query ভাষা) ব্যবহার করে করা যেতে পারে। SQL হল একটি প্রোগ্রামিং ভাষা যা query ব্যবহার করা যেতে পারে, একটি রিলেশনাল database-এ সংরক্ষিত ডেটা সংজ্ঞায়িত এবং ম্যানিপুলেট করতে পারে। </span></p><h2><span>SQL এবং রিলেশনাল ডাটাবেসের সুবিধা</span></h2><p>SQL প্রায় ডাটাবেসের মতোই সর্বব্যাপী, এবং সঙ্গত কারণে। এখানে SQL শেখার এবং ব্যবহার করার কিছু সুবিধা রয়েছে:</p><ul><li><strong>দ্রুত: </strong>রিলেশনাল ডাটাবেস, যে ধরনের SQL এর জন্য ডিজাইন করা হয়েছে, প্রায় তাৎক্ষণিকভাবে প্রচুর পরিমাণে ডেটা ফেরত দিতে পারে ইনডেক্সিং এবং অপ্টিমাইজ করা query প্রক্রিয়াকরণের জন্য।</li><li><strong>শিখতে সহজ: </strong>অনেক প্রোগ্রামিং ভাষার বিপরীতে, SQL ইংরেজি-এর মতো syntax ব্যবহার করে, যা এটিকে বাছাই করা অনেক সহজ করে তোলে। এর পঠনযোগ্যতা users এর ফাংশন এবং গঠন শেখার উপর ফোকাস করতে দেয়।</li><li><strong>নির্ভরযোগ্য: </strong>রিলেশনাল ডাটাবেসগুলি একটি কঠোর কাঠামো প্রয়োগ করে ডেটা নির্ভুলতা নিশ্চিত করতে সহায়তা করে যা ডেটা সন্নিবেশ করার আগে অবশ্যই ফিট হতে হবে।</li><li><strong>নমনীয়: </strong>SQL কোয়েরি করার ক্ষমতার বিস্তৃত পরিসর অফার করে, যা users কে বৃহৎ মাপের ডেটা বিশ্লেষণ দক্ষতার সাথে সম্পাদন করতে দেয়।</li></ul><p><span>হাত পেতে ON</span></p><p></p><p><img alt="An illustration of a laptop displaying a terminal window used to access and interact with an SQL database." src="https://cdn-images.tryhackme.com/user-uploads/66c513e4445cb5649e636a36/room-content/66c513e4445cb5649e636a36-1727687461547.png"/></p><p>এখন যেহেতু আমরা SQL কী তা কভার করেছি, এখন সময় এসেছে হাত-পাতে এবং নিজে ব্যবহার শুরু করার! সবুজ "স্টার্ট ল্যাব মেশিন" button ক্লিক করুন। মেশিনটি স্প্লিট-স্ক্রিন ভিউতে শুরু হবে। VM দৃশ্যমান না হলে, পৃষ্ঠার শীর্ষে নীল শো স্প্লিট ভিউ button ব্যবহার করুন। মেশিনটি বুট করা শেষ হলে, terminal খুলুন এবং নিম্নলিখিত command চালান:</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">MySQL সেট আপ করা হচ্ছে</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">mysql <span class="token parameter variable">-u</span> root <span class="token parameter variable">-p</span></span></span></code></pre></div></div><p>একবার password জন্য অনুরোধ করা হলে, লিখুন:</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">MySQL সেট আপ করা হচ্ছে</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">CyberLab</span></span></code></pre></div></div><p>output নিম্নলিখিত হিসাবে দেখতে হবে:</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">MySQL সেট আপ করা হচ্ছে</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">user@CyberLab</span></span><span class="token shell-symbol important">$</span><span class="token bash language-bash">mysql <span class="token parameter variable">-u</span> root <span class="token parameter variable">-p</span></span></span><span class="token output">Enter password: 
Welcome to the MySQL monitor.  Commands end with ; or \g.
Your MySQL connection id is 8
Server version: 8.0.39-0ubuntu0.20.04.1 (Ubuntu)

Copyright (c) 2000, 2024, Oracle and/or its affiliates.

Oracle is a registered trademark of Oracle Corporation and/or its
affiliates. Other names may be trademarks of their respective
owners.

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

mysql&gt; </span></code></pre></div></div><p>এটি কভার করে, আপনি SQL ব্যবহার (এবং শেখা) শুরু করতে প্রস্তুত!</p></div>

## Database এবং Table বিবৃতি

<div><h2><span>শেখার সময়</span></h2><h2><span><span><span>এখন, মজার অংশ! এখন সময় SQL শেখা শুরু করার এবং ডাটাবেসের সাথে ইন্টারঅ্যাক্ট করার জন্য এটি কীভাবে ব্যবহার করা যায়। এই কাজটিতে, আমরা database এবং table স্টেটমেন্ট ব্যবহার করতে শিখতে শুরু করতে যাচ্ছি। সর্বোপরি, এই বিবৃতিগুলি আমাদের প্রাথমিকভাবে আমাদের ডাটাবেস/টেবিল তৈরি করতে হবে এবং শুরু করতে হবে। </span><br/></span></span></h2><h2><span>Database বিবৃতি</span></h2><h3><span><strong>CREATE DATABASE</strong></span></h3><p></p><p><span>যদি একটি নতুন database প্রয়োজন হয়, আপনি প্রথম পদক্ষেপটি এটি তৈরি করবেন। এটি ব্যবহার করে SQL এ করা যেতে পারে </span><code>CREATE DATABASE</code><span> বিবৃতি এটি নিম্নলিখিত syntax ব্যবহার করে করা হবে:</span></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE DATABASE database_name;</span></span></code></pre></div></div><p><span>একটি database নামের একটি তৈরি করতে নিম্নলিখিত command চালান </span><code>thm_bookmarket_db</code><span>:</span></p><p></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE DATABASE thm_bookmarket_db;</span></span></code></pre></div></div><p></p><div><h3><span><strong>SHOW DATABASES</strong></span></h3><h3><span><span><span>এখন আমরা একটি database তৈরি করেছি, আমরা এটি ব্যবহার করে দেখতে পারি </span><code><span>SHOW DATABASES</span></code><span> বিবৃতি দ </span><code><span>SHOW DATABASES</span></code><span> বিবৃতি বর্তমান ডাটাবেসের একটি তালিকা প্রদান করবে। নিম্নলিখিত হিসাবে বিবৃতি চালান:</span></span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; SHOW DATABASES;</span></span></code></pre></div></div><h3><span>ফিরে আসা তালিকায়, আপনি দেখতে হবে database আপনি সবেমাত্র তৈরি করেছেন এবং কিছু ডাটাবেস যা দ্বারা অন্তর্ভুক্ত করা হয়েছে default (mysql, information_scheme, performance_scheme এবং sys), যা বিভিন্ন উদ্দেশ্যে ব্যবহৃত হয় যা সক্ষম করে mysql থেকে function. এছাড়াও এই পাঠের জন্য প্রয়োজনীয় বিভিন্ন টেবিল রয়েছে।</span></h3><h3><span><strong>USE DATABASE</strong></span></h3><h3><span><span><span>একবার একটি database তৈরি হয়ে গেলে, আপনি এটির সাথে ইন্টারঅ্যাক্ট করতে চাইতে পারেন৷ আমরা এটির সাথে ইন্টারঅ্যাক্ট করার আগে, আমাদের mysql কোন database এর সাথে ইন্টারঅ্যাক্ট করতে চাই (তাই এটি জানে যে কোন database পরবর্তী queries এর বিরুদ্ধে চালাতে হবে)। database সেট করতে আমরা এইমাত্র সক্রিয় database হিসাবে তৈরি করেছি, আমরা চালাব </span><code><span>USE</span></code><span> নিম্নরূপ বিবৃতি (আপনার মেশিনে এটি চালানো নিশ্চিত করুন):</span></span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; USE thm_bookmarket_db;</span></span></code></pre></div></div><h3><span><strong>DROP DATABASE</strong></span></h3><h3><span><span><span>একবার একটি database আর প্রয়োজন হয় না (হয়তো এটি পরীক্ষার উদ্দেশ্যে তৈরি করা হয়েছিল, বা আর প্রয়োজন নেই), এটি ব্যবহার করে সরানো যেতে পারে </span><code><span>DROP</span></code><span> বিবৃতি একটি database সরাতে, আমরা নিম্নলিখিত বিবৃতিটি ব্যবহার করব syntax (যদিও, আমাদের ক্ষেত্রে, আমরা আমাদের database রাখতে চাই, তাই এটি নিজে চালানোর দরকার নেই!):</span></span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DROP database database_name;</span></span></code></pre></div></div><h2><span>Table বিবৃতি</span></h2><h3><span><span><span>এখন যেহেতু আপনি ডাটাবেস তৈরি করতে, তালিকাভুক্ত করতে, ব্যবহার করতে এবং অপসারণ করতে পারেন, এটা পরীক্ষা করার সময় যে আমরা কীভাবে সেই ডাটাবেসগুলিকে টেবিলের সাথে পূরণ করব এবং সেই টেবিলগুলির সাথে ইন্টারঅ্যাক্ট করব।</span></span></span></h3><h3><span><strong>CREATE TABLE</strong></span></h3><h3><span><span>database বিবৃতিগুলির যুক্তি অনুসরণ করে, টেবিল তৈরি করাও একটি ব্যবহার করে <code>CREATE</code> বিবৃতি একবার একটি database সক্রিয় হলে (আপনি চালান <code>USE</code> এর উপর বিবৃতি), ক table নিম্নলিখিত বিবৃতি ব্যবহার করে এটির মধ্যে তৈরি করা যেতে পারে syntax:</span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE TABLE example_table_name (
    example_column1 data_type,
    example_column2 data_type,
    example_column3 data_type
);</span></span></code></pre></div></div><h3><span>আপনি দেখতে পাচ্ছেন, এখানে আরও কিছুটা জড়িত রয়েছে। ডাটাবেস 101 টাস্কে, আমরা কভার করেছি কিভাবে এবং কখন একটি table তৈরি করা হয়; columns সেই table-এ কোন record তৈরি করবে, সেইসাথে সেই column-এর মধ্যে কোন ডেটা টাইপ থাকবে বলে আশা করা হচ্ছে তা অবশ্যই সিদ্ধান্ত নিতে হবে। এটাই এখানে এই syntax দ্বারা প্রতিনিধিত্ব করা হয়েছে৷ উদাহরণে, columns 3টি উদাহরণ রয়েছে, কিন্তু SQL অনেকগুলিকে সমর্থন করে (1000-এর বেশি)৷ আমাদের জনসংখ্যার চেষ্টা করা যাক <code>thm_bookmarket_db</code> নিম্নলিখিত বিবৃতি ব্যবহার করে একটি table সহ:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; CREATE TABLE book_inventory (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    book_name VARCHAR(255) NOT NULL,
    publication_date DATE
);</span></span></code></pre></div></div><h3><span>এই বিবৃতিটি একটি table তৈরি করবে৷ <code>book_inventory</code> তিনটি columns সহ: <code>book_id</code>, <code>book_name</code> এবং <code>publication_date</code>. <code>book_id</code> একটি <code>INT</code> (পূর্ণসংখ্যা) যেহেতু এটি শুধুমাত্র একটি সংখ্যা হওয়া উচিত, <code>AUTO_INCREMENT</code> বর্তমান আছে, যার অর্থ ঢোকানো প্রথম বইটিকে book_id 1 বরাদ্দ করা হবে, ঢোকানো দ্বিতীয় বইটিকে 2-এর একটি book_id বরাদ্দ করা হবে, ইত্যাদি। অবশেষে, <code>book_id</code> হিসাবে সেট করা হয় <code>PRIMARY KEY</code> যেহেতু এটি আমাদের table-এ একটি বই record স্বতন্ত্রভাবে সনাক্ত করার উপায় হবে (এবং একটি table-এ একটি প্রাথমিক উপস্থিত থাকতে হবে)। </span></h3><h3><span>Book_name এর ডেটা টাইপ আছে </span><code>VARCHAR(255)</code><span>, যার অর্থ এটি variable অক্ষর ব্যবহার করতে পারে (পাঠ্য/সংখ্যা/বিরাম চিহ্ন) এবং 255 অক্ষরের একটি সীমা সেট করা হয়েছে এবং </span><code>NOT NULL</code><span>, মানে এটি খালি হতে পারে না (তাই যদি কেউ এই table-এ একটি record ঢোকানোর চেষ্টা করে কিন্তু book_name খালি থাকে তবে তা প্রত্যাখ্যান করা হবে। Publication_date ডেটা টাইপ হিসাবে সেট করা হয়েছে </span><code>DATE</code><span>.</span></h3><h3><span><span><strong><span>SHOW TABLES</span></strong></span></span></h3><h3><span>আমরা যেমন SHOW স্টেটমেন্ট ব্যবহার করে ডাটাবেস তালিকাভুক্ত করতে পারি, তেমনি আমরা আমাদের বর্তমানে সক্রিয় database (যে databaseটিতে আমরা শেষবার USE স্টেটমেন্ট ব্যবহার করেছিলাম) টেবিলগুলি তালিকাভুক্ত করতে পারি। নিম্নলিখিত command চালান, এবং আপনি এইমাত্র তৈরি করেছেন table দেখতে হবে:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; SHOW TABLES;</span></span></code></pre></div></div><h3><strong><span>DESCRIBE</span></strong></h3><h3><span>table (এবং তাদের ডেটা টাইপ) এর মধ্যে columns কী রয়েছে তা যদি আমরা জানতে চাই তবে আমরা সেগুলি ব্যবহার করে বর্ণনা করতে পারি <code>DESCRIBE</code> command (যাকে সংক্ষেপে বলা যেতে পারে <code>DESC</code>) নিচের command ব্যবহার করে আপনি যে table তৈরি করেছেন তা বর্ণনা করুন:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DESCRIBE book_inventory;</span></span></code></pre></div></div><h3><span>এটি আপনাকে table এর একটি বিশদ দৃশ্য দেবে:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">DROP Syntax</div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DESCRIBE book_inventory;
+------------------+--------------+------+-----+---------+----------------+
| Field            | Type         | Null | Key | Default | Extra          |
+------------------+--------------+------+-----+---------+----------------+
| book_id          | int          | NO   | PRI | NULL    | auto_increment |
| book_name        | varchar(255) | NO   |     | NULL    |                |
| publication_date | date         | YES  |     | NULL    |                |
+------------------+--------------+------+-----+---------+----------------+
3 rows in set (0.02 sec)</span></span></code></pre></div></div><h3><span><strong>ALTER</strong></span></h3><h3><span>একবার আপনি একটি table তৈরি করলে, এমন একটি সময় আসতে পারে যখন ডেটাসেটের জন্য আপনার প্রয়োজন পরিবর্তন হবে এবং আপনাকে table পরিবর্তন করতে হবে। এটি ব্যবহার করে করা যেতে পারে <code>ALTER</code> বিবৃতি এখন কল্পনা করা যাক যে আমরা সিদ্ধান্ত নিয়েছি যে আমরা আসলে আমাদের বইয়ের তালিকায় একটি column রাখতে চাই যাতে প্রতিটি বইয়ের জন্য পৃষ্ঠা সংখ্যা থাকে। নিম্নলিখিত বিবৃতি ব্যবহার করে আমাদের table এ এটি যুক্ত করুন:</span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; ALTER TABLE book_inventory
ADD page_count INT;</span></span></code></pre></div></div><h3><span>দ <code>ALTER</code> table-এ পরিবর্তন করার জন্য স্টেটমেন্ট ব্যবহার করা যেতে পারে, যেমন columns নাম পরিবর্তন করা, column-এ ডেটা টাইপ পরিবর্তন করা বা column অপসারণ করা। </span></h3><h3><span><strong>DROP</strong></span></h3><h3><span><span>একটি database অপসারণের অনুরূপ, আপনি ব্যবহার করে টেবিলগুলিও সরাতে পারেন <code>DROP</code> বিবৃতি আমাদের এটি করার দরকার নেই, তবে আপনি এটির জন্য যে syntax ব্যবহার করবেন তা হল:</span></span></h3><div class="terminal-container"><div class="terminal-content"><div class="terminal-top"><span>Terminal</span></div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output"><span class="token output">mysql&gt; DROP TABLE table_name;</span></span></code></pre></div></div></div></div>

## CRUD অপারেশন

<div><h2><span>CRUD</span></h2><p><b>CRUD</b> জন্য দাঁড়ায় <b>C</b>খাওয়া, <b>R</b>ইড <b>U</b>pdate, এবং <b>D</b>elete, যা ডেটা পরিচালনা করে এমন system-এর মৌলিক ক্রিয়াকলাপ হিসাবে বিবেচিত হয়।</p><p>এর সাথে কাজ করার সময় এই সমস্ত ভিন্ন ক্রিয়াকলাপগুলি অন্বেষণ করা যাক <b>MySQL</b>. পরবর্তী দুটি কাজে, আমরা ব্যবহার করা হবে <b>বই </b>table যা database এর অংশ <b>thm_books</b>. আমরা বিবৃতি দিয়ে এটি অ্যাক্সেস করতে পারেন <code>use thm_books;</code>.</p><h3><span>অপারেশন তৈরি করুন (INSERT)</span></h3><p>দ <b>তৈরি করুন</b> অপারেশন একটি table এ নতুন records তৈরি করবে। MySQL-এ, বিবৃতি ব্যবহার করে এটি অর্জন করা যেতে পারে <code>INSERT INTO</code>, নীচে দেখানো হিসাবে.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; INSERT INTO books (id, name, published_date, description)
    VALUES (1, "Android Security Internals", "2014-10-14", "An In-Depth Guide to Android's Security Architecture");

Query OK, 1 row affected (0.01 sec)
</span></code></pre></div></div><br/><p>আমরা পর্যবেক্ষণ করতে পারেন, <code>INSERT INTO</code> বিবৃতি একটি table নির্দিষ্ট করে, এই ক্ষেত্রে, <b>বই</b>, যেখানে আপনি একটি নতুন record যোগ করতে পারেন; columns <b>আইডি</b>, <b>নাম</b>, <b>প্রকাশিত_তারিখ</b>, এবং <b>বর্ণনা</b> table-এ records হল। এই উদাহরণে, একটি নতুন record সঙ্গে একটি <b>আইডি</b> এর  <b>1</b>, ক <b>নাম</b> এর <b>"Android Security অভ্যন্তরীণ</b>", ক <b>প্রকাশিত_তারিখ</b> এর "<b>2014-10-14</b>", এবং ক <b>বর্ণনা</b> বলে "<b>Android Security অভ্যন্তরীণ security অভ্যন্তরীণ Android ডিভাইসগুলির সম্পূর্ণ ধারণা প্রদান করে</b>"যোগ করা হয়েছে।</p><p><b>দ্রষ্টব্য:</b> এই অপারেশনটি ইতিমধ্যেই database-এ বিদ্যমান তাই query চালানোর প্রয়োজন নেই৷</p><h3><span>অপারেশন পড়ুন (SELECT)</span></h3><p>দ <b>পড়ুন</b> অপারেশন, নাম অনুসারে, table থেকে তথ্য পড়তে বা পুনরুদ্ধার করতে ব্যবহৃত হয়। আমরা একটি column বা সমস্ত columns একটি table থেকে আনতে পারি <code>SELECT</code> বিবৃতি, পরবর্তী উদাহরণে দেখানো হয়েছে।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT * FROM books;
+----+----------------------------+----------------+------------------------------------------------------+
| id | name                       | published_date | description                                          |
+----+----------------------------+----------------+------------------------------------------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture |
+----+----------------------------+----------------+------------------------------------------------------+

1 row in set (0.00 sec)         
</span></code></pre></div></div><br/><p>উপরের output <code>SELECT</code> বিবৃতি একটি দ্বারা অনুসরণ করা হয় <code>*</code> চিহ্ন নির্দেশ করে যে সমস্ত columns পুনরুদ্ধার করা উচিত, তারপরে <code>FROM</code> ধারা এবং table নাম, এই ক্ষেত্রে, <b>বই</b>.</p><p><span>যদি আমরা একটি নির্দিষ্ট column নির্বাচন করতে চাই <b>নাম</b> এবং <b>বর্ণনা</b>, আমরা পরিবর্তে তাদের নির্দিষ্ট করা উচিত </span><code>*</code><span> প্রতীক, নীচে দেখানো হিসাবে।</span><br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT name, description FROM books;
+----------------------------+------------------------------------------------------+
| name                       | description                                          |
+----------------------------+------------------------------------------------------+
| Android Security Internals | An In-Depth Guide to Android's Security Architecture |
+----------------------------+------------------------------------------------------+

1 row in set (0.00 sec)         
</span></code></pre></div></div><br/><h3><span>Update অপারেশন (UPDATE)</span></h3><p>দ <b>Update</b> অপারেশন একটি table এর মধ্যে বিদ্যমান record পরিবর্তন করে এবং একই বিবৃতি, <code>UPDATE</code>, এই জন্য ব্যবহার করা যেতে পারে.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; UPDATE books
    SET description = "An In-Depth Guide to Android's Security Architecture."
    WHERE id = 1;

Query OK, 1 row affected (0.00 sec)
Rows matched: 1  Changed: 1  Warnings: 0     
</span></code></pre></div></div><br/><p>দ <code>UPDATE</code> বিবৃতি table নির্দিষ্ট করে, এই ক্ষেত্রে, <b>বই</b>, এবং তারপর আমরা ব্যবহার করতে পারেন <code>SET</code> column নামের পরে আমরা update করব। দ <code>WHERE</code> ধারাটি উল্লেখ করে যে কোন row থেকে update ধারাটি পূরণ করা হয়, এই ক্ষেত্রে, যার সাথে <b>আইডি 1</b>.</p><h3><span>অপারেশন মুছুন (DELETE)</span></h3><p>দ <b>মুছে ফেলুন</b> অপারেশন একটি table থেকে records সরিয়ে দেয়। আমরা এর সাথে এটি অর্জন করতে পারি <code>DELETE</code> বিবৃতি</p><p><b>দ্রষ্টব্য: </b>query চালানোর কোন প্রয়োজন নেই। এই এন্ট্রিটি মুছে ফেলা হলে তা আসন্ন কার্যগুলিতে বাকি উদাহরণগুলিকে প্রভাবিত করবে৷</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; DELETE FROM books WHERE id = 1;

Query OK, 1 row affected (0.00 sec)    
</span></code></pre></div></div><br/><p>উপরে, আমরা পর্যবেক্ষণ করতে পারেন <code>DELETE</code> বিবৃতি দ্বারা অনুসরণ <code>FROM</code> ধারা, যা আমাদের table নির্দিষ্ট করতে দেয় যেখানে record সরানো হবে, এই ক্ষেত্রে, <b>বই</b>, দ্বারা অনুসরণ <code>WHERE</code> ধারা যা নির্দেশ করে যে এটি এমন একটি হওয়া উচিত যেখানে <b>আইডি</b> হয় <b>1</b>.</p><h3><span>সারাংশ</span></h3><p>সংক্ষেপে, <b>CRUD</b> ডাটা অপারেশনের জন্য এবং ডাটাবেসের সাথে ইন্টারঅ্যাক্ট করার সময় অপারেশনের ফলাফলগুলি মৌলিক। তাদের সাথে যুক্ত বিবৃতি নীচে তালিকাভুক্ত করা হয়.</p><ul><li><b>তৈরি করুন (INSERT বিবৃতি)</b> - table এ একটি নতুন record যোগ করে।</li><li><b>পড়ুন (SELECT বিবৃতি)</b> - table থেকে record পুনরুদ্ধার করে।</li><li><b>Update (UPDATE বিবৃতি)</b> - table-এ বিদ্যমান ডেটা পরিবর্তন করে।</li><li><b>মুছুন (DELETE বিবৃতি)</b> - table থেকে record সরিয়ে দেয়।</li></ul><p>এই ক্রিয়াকলাপগুলি আমাদের database এর মধ্যে কার্যকরভাবে ডেটা পরিচালনা এবং ম্যানিপুলেট করতে সক্ষম করে৷<br/></p></div>

## ধারা

<div><p>একটি ধারা একটি বিবৃতির একটি অংশ যা সাধারণত একটি প্রাথমিক বিবৃতি দ্বারা ডেটা ম্যানিপুলেট হওয়ার মানদণ্ড নির্দিষ্ট করে। ক্লজগুলি আমাদের ডেটার ধরন এবং কীভাবে এটি পুনরুদ্ধার বা সাজানো উচিত তা নির্ধারণ করতে সহায়তা করতে পারে। </p><p><span>পূর্ববর্তী কাজগুলিতে, আমরা ইতিমধ্যে কিছু ধারা ব্যবহার করেছি, যেমন </span><code>FROM</code><span> এটি table নির্দিষ্ট করতে ব্যবহৃত হয় যা আমরা আমাদের বিবৃতি দিয়ে অ্যাক্সেস করছি এবং </span><code>WHERE</code><span>, যা নির্দিষ্ট করে কোন records ব্যবহার করা উচিত।</span><br/></p><p><span>এই কাজটি অন্যান্য ধারাগুলিতে ফোকাস করবে: </span><code>DISTINCT</code><span>, </span><code>GROUP BY</code><span>, </span><code>ORDER BY</code><span>, এবং </span><code>HAVING</code><span>.</span><br/></p><p>এই টাস্কে, আমরা ব্যবহার চালিয়ে যাব <b>বই</b> table যা database এর অংশ <b>thm_books</b>. আমরা বিবৃতি দিয়ে এটি অ্যাক্সেস করতে পারেন <code>use thm_books;</code>.</p><h3><span>DISTINCT ধারা</span></h3><p>দ <code>DISTINCT</code> একটি query করার সময় ডুপ্লিকেট records এড়াতে ধারা ব্যবহার করা হয়, শুধুমাত্র অনন্য মান প্রদান করে।</p><p><span>আসুন একটি query ব্যবহার করি </span><code>SELECT * FROM books</code><span> এবং নীচের ফলাফলগুলি পর্যবেক্ষণ করুন।</span><br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT * FROM books;
+----+----------------------------+----------------+--------------------------------------------------------+
| id | name                       | published_date | description                                            |
+----+----------------------------+----------------+--------------------------------------------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In                 |
|  6 | Ethical Hacking            | 2021-11-02     |                                                        |
+----+----------------------------+----------------+--------------------------------------------------------+

6 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>query-এর output table-এর সমস্ত বিষয়বস্তু প্রদর্শন করে <b>বই</b>, এবং record <b>Ethical Hacking</b> দুইবার প্রদর্শিত হয়। এর আবার query সঞ্চালন করা যাক, কিন্তু এই সময়, ব্যবহার করে <code>DISTINCT</code> ধারা<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT DISTINCT name FROM books;
+----------------------------+
| name                       |
+----------------------------+
| Android Security Internals |
| Bug Bounty Bootcamp        |
| Car Hacker's Handbook      |
| Designing Secure Software  |
| Ethical Hacking            |
+----------------------------+

5 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>output দেখায় যে শুধুমাত্র পাঁচটি rows ফেরত দেওয়া হয়েছে, এবং শুধুমাত্র একটি উদাহরণ <b>Ethical Hacking</b> record প্রদর্শিত হয়।</p><h3><span>GROUP BY ধারা</span></h3><p>দ <code>GROUP BY</code> ধারা একাধিক records এবং থেকে ডেটা একত্রিত করে <b>গ্রুপ</b> query columns-এ ফলাফল। এটি ফাংশন একত্রিত করার জন্য সহায়ক হতে পারে।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT name, COUNT(*)
    FROM books
    GROUP BY name;
+----------------------------+----------+
| name                       | COUNT(*) |
+----------------------------+----------+
| Android Security Internals |        1 |
| Bug Bounty Bootcamp        |        1 |
| Car Hacker's Handbook      |        1 |
| Designing Secure Software  |        1 |
| Ethical Hacking            |        2 |
+----------------------------+----------+

5 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের উদাহরণে, records <b>বই</b> table এর ফলাফল দ্বারা পুনরায় গোষ্ঠীবদ্ধ হয়৷ <code>COUNT</code> function. আমরা ইতিমধ্যে এটা জানি <b>Ethical hacking</b> দুইবার তালিকাভুক্ত করা হয়েছে, তাই মোট <b>গণনা</b> হল 2, শেষে স্থাপন করা হয়েছে যেহেতু এটি <strong>দলবদ্ধ</strong><b> দ্বারা</b> গণনা</p><h3><span>ORDER BY ধারা</span></h3><p>দ <code>ORDER BY</code> একটি query দ্বারা প্রত্যাবর্তিত records ক্রমবর্ধমান বা অবরোহী ক্রমে সাজানোর জন্য ধারা ব্যবহার করা যেতে পারে। মত ফাংশন ব্যবহার করে <code>ASC</code> এবং <code>DESC</code> পরবর্তী দুটি উদাহরণে নীচে দেখানো হিসাবে, এটি সম্পন্ন করতে আমাদের সাহায্য করতে পারে।</p><b>ASCENDING ORDER</b><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    ORDER BY published_date ASC;
+----+----------------------------+----------------+--------------------------------------------------------+
| id | name                       | published_date | description                                            |
+----+----------------------------+----------------+--------------------------------------------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In                 |
|  6 | Ethical Hacking            | 2021-11-02     |                                                        |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 |
+----+----------------------------+----------------+--------------------------------------------------------+

6 rows in set (0.00 sec)
</span></code></pre></div></div><br/><b>DESCENDING ORDER</b><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    ORDER BY published_date DESC;
+----+----------------------------+----------------+--------------------------------------------------------+
| id | name                       | published_date | description                                            |
+----+----------------------------+----------------+--------------------------------------------------------+
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In                 |
|  6 | Ethical Hacking            | 2021-11-02     |                                                        |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     |
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   |
+----+----------------------------+----------------+--------------------------------------------------------+

6 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>ব্যবহার করে আরোহী ক্রম অনুসারে বাছাই করার সময় আমরা পার্থক্যটি পর্যবেক্ষণ করতে পারি <code>ASC</code> এবং ব্যবহার করে অবরোহী ক্রমে <code>DESC</code>, উভয় ব্যবহার করে <b>প্রকাশিত_তারিখ</b> রেফারেন্স হিসাবে।<br/></p><br/><h3><span>HAVING ধারা</span></h3><p>দ <code>HAVING</code> শর্তের উপর ভিত্তি করে records-এর গোষ্ঠী বা ফলাফলগুলি ফিল্টার করতে অন্যান্য ধারাগুলির সাথে ক্লজ ব্যবহার করা হয়। ক্ষেত্রে <code>GROUP BY</code>, এটা শর্ত মূল্যায়ন করে <code>TRUE</code> বা <code>FALSE</code>, অসদৃশ <code>WHERE</code> ধারা <code>HAVING</code> সমষ্টি সঞ্চালিত হওয়ার পরে ফলাফলগুলি ফিল্টার করে।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT name, COUNT(*)
    FROM books
    GROUP BY name
    HAVING name LIKE '%Hack%';
+-----------------------+----------+
| name                  | COUNT(*) |
+-----------------------+----------+
| Car Hacker's Handbook |        1 |
| Ethical Hacking       |        2 |
+-----------------------+----------+

2 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের উদাহরণে, আমরা লক্ষ্য করতে পারি যে query শব্দটি ধারণ করে এমন নাম দিয়ে বই ফেরত দেয় <b>হ্যাক</b> এবং সঠিক গণনা, যেমন আমরা আগে শিখেছি।</p></div>

## অপারেটর

<div><p>সাথে কাজ করার সময় <b>SQL</b> এবং যুক্তি এবং তুলনা নিয়ে কাজ করা, <b>অপারেটর</b> ফিল্টার এবং কার্যকরভাবে ডেটা ম্যানিপুলেট করার আমাদের উপায়। <span>এই অপারেটরগুলি বোঝা আমাদের আরও সুনির্দিষ্ট এবং শক্তিশালী queries তৈরি করতে সাহায্য করবে৷ </span><span>পরবর্তী দুটি কাজে, আমরা ব্যবহার করা হবে <b>বই</b> table যা database এর অংশ</span><b>thm_books2</b><span>. আমরা বিবৃতি দিয়ে এটি অ্যাক্সেস করতে পারেন</span><code>use thm_books2;</code><span>.</span></p><h2><span>লজিক্যাল অপারেটর</span></h2><p>এই অপারেটরগুলি একটি শর্তের সত্যতা পরীক্ষা করে এবং একটি বুলিয়ান মান ফেরত দেয় <code>TRUE</code> বা <code>FALSE</code>. এর পরে এই অপারেটর কিছু অন্বেষণ করা যাক.<br/></p><h3><span>LIKE অপারেটর</span></h3><p>দ <code>LIKE</code> অপারেটর সাধারণত ক্লজের সাথে ব্যবহার করা হয় <code>WHERE</code> একটি column এর মধ্যে নির্দিষ্ট প্যাটার্নের জন্য ফিল্টার করার জন্য। আসুন আমাদের DataBase থেকে query এর ব্যবহারের একটি উদাহরণ ব্যবহার করা চালিয়ে যাই।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE description LIKE "%guide%";
+----+----------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                            | category           |
+----+----------------------------+----------------+--------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture   | Defensive Security |
|  2 | Bug Bounty Bootcamp        | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                     | Offensive Security |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
+----+----------------------------+----------------+--------------------------------------------------------+--------------------+

4 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>উপরের query ফিল্টার করা বই থেকে records এর একটি তালিকা প্রদান করে, কিন্তু যেগুলি ব্যবহার করে <code>WHERE</code> ক্লজ যা ব্যবহার করে গাইড শব্দটি ধারণ করে <code>LIKE</code> অপারেটর<br/></p><h3><span>AND অপারেটর</span></h3><p>দ <code>AND</code> অপারেটর একটি query এর মধ্যে একাধিক শর্ত ব্যবহার করে এবং ফেরত দেয় <code>TRUE</code> যদি তাদের সব সত্য হয়.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE category = "Offensive Security" AND name = "Bug Bounty Bootcamp"; 
+----+---------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                | published_date | description                                            | category           |
+----+---------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
+----+---------------------+----------------+--------------------------------------------------------+--------------------+
    
1 row in set (0.00 sec)  
</span></code></pre></div></div><br/><p>উপরের query নামের সাথে বইটি ফেরত দেয় <b>Bug বাউন্টি বুটক্যাম্প</b>, যা এর বিভাগের অধীনে <b>Offensive Security</b>.<br/></p><h3><span>OR অপারেটর</span></h3><p>দ <code>OR</code> অপারেটর queries এর মধ্যে একাধিক শর্ত একত্রিত করে এবং ফেরত দেয় <code>TRUE</code> যদি এই শর্তগুলির মধ্যে অন্তত একটি সত্য হয়।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE name LIKE "%Android%" OR name LIKE "%iOS%"; 
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query বই ফেরত দেয় যার <b>নাম</b> হয় অন্তর্ভুক্ত <b>Android</b> বা <b>IOS</b>.<br/></p><h3><span>NOT অপারেটর</span></h3><p>দ <code>NOT</code> অপারেটর একটি বুলিয়ান অপারেটরের মানকে বিপরীত করে, আমাদের একটি নির্দিষ্ট শর্ত বাদ দেওয়ার অনুমতি দেয়।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE NOT description LIKE "%guide%";
+----+-----------------+----------------+----------------------------------------+--------------------+
| id | name            | published_date | description                            | category           |
+----+-----------------+----------------+----------------------------------------+--------------------+
|  5 | Ethical Hacking | 2021-11-02     | A Hands-on Introduction to Breaking In | Offensive Security |
+----+-----------------+----------------+----------------------------------------+--------------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query ফলাফল প্রদান করে যেখানে বর্ণনায় শব্দটি নেই <b>গাইড</b>.<br/></p><h3><span>BETWEEN অপারেটর</span></h3><p>দ <code>BETWEEN</code> অপারেটর আমাদের পরীক্ষা করার অনুমতি দেয় যদি একটি সংজ্ঞায়িত মধ্যে একটি মান বিদ্যমান থাকে <b>পরিসীমা</b>.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE id BETWEEN 2 AND 4;
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                      | published_date | description                                            | category           |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp       | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  3 | Car Hacker's Handbook     | 2016-02-25     | A Guide for the Penetration Tester                     | Offensive Security |
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query বই ফেরত দেয় যার <b>আইডি</b> হয় <b>2 এর মধ্যে </b>এবং<b> 4</b>.</p><h2><span>তুলনা অপারেটর</span></h2><p>তুলনা অপারেটরগুলি মান তুলনা করতে এবং তারা নির্দিষ্ট মানদণ্ড পূরণ করে কিনা তা পরীক্ষা করতে ব্যবহৃত হয়।<br/></p><h3><span>অপারেটরের সমান</span></h3><p>দ <code>=</code> (সমান) অপারেটর দুটি অভিব্যক্তির তুলনা করে এবং তারা সমান কিনা তা নির্ধারণ করে, অথবা একটি নির্দিষ্ট column-এ একটি মান অন্যটির সাথে মেলে কিনা তা পরীক্ষা করতে পারে।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE name = "Designing Secure Software";
+----+---------------------------+----------------+------------------------+--------------------+
| id | name                      | published_date | description            | category           |
+----+---------------------------+----------------+------------------------+--------------------+
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers | Defensive Security |
+----+---------------------------+----------------+------------------------+--------------------+

1 row in set (0.10 sec)
</span></code></pre></div></div><br/><p>উপরের query এর সাথে বইটি ফেরত দেয় <b>সঠিক নাম ডিজাইনিং সিকিউর Software</b>.</p><h3><span>অপারেটরের সমান নয়</span></h3><p>দ <code>!=</code> (সমান নয়) অপারেটর অভিব্যক্তি এবং পরীক্ষার তুলনা করে যদি তারা সমান না হয়; এটি একটি column এর মধ্যে একটি মান থেকে আলাদা কিনা তাও পরীক্ষা করে।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE category != "Offensive Security";
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
|  4 | Designing Secure Software  | 2021-12-21     | A Guide for Developers                               | Defensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

2 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query বই ফেরত দেয় <b>ছাড়া </b>যাদের <b>বিভাগ </b>হয় <b>Offensive Security</b>.</p><h3><span>অপারেটরের চেয়ে কম</span></h3><p>অপারেটরের চেয়ে কম</p><p>দ <code>&lt; </code>(এর চেয়ে কম) অপারেটর তুলনা করে যদি প্রদত্ত মান সহ অভিব্যক্তি প্রদত্ত একের চেয়ে কম হয়।</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &lt; "2020-01-01";
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                   | Offensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

2 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query প্রকাশিত বইগুলি ফেরত দেয়৷ <b>জানুয়ারী 1, 2020 এর আগে</b>.</p><h3><span>অপারেটরের চেয়ে বড়</span></h3><p>দ <code>&gt;</code> (এর চেয়ে বড়) অপারেটর তুলনা করে যদি প্রদত্ত মান সহ অভিব্যক্তি প্রদত্ত একের চেয়ে বড় হয়।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &gt; "2020-01-01";
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                      | published_date | description                                            | category           |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp       | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
|  5 | Ethical Hacking           | 2021-11-02     | A Hands-on Introduction to Breaking In                 | Offensive Security |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query প্রকাশিত বই ফেরত দেয় <b>পরে</b><b>জানুয়ারী 1, 2020</b>.</p><h3><span>এর থেকে কম বা সমান এবং বৃহত্তর  </span><span>এর চেয়ে বা সমান </span><span>অপারেটর</span></h3><p>দ <code>&lt;=</code> (কম বা সমান) অপারেটর তুলনা করে যদি প্রদত্ত মান সহ অভিব্যক্তি প্রদত্ত একের চেয়ে কম বা সমান হয়। অন্যদিকে, দ <code>&gt;=</code> (এর চেয়ে বড় বা সমান) অপারেটর তুলনা করে যদি প্রদত্ত মান সহ অভিব্যক্তি প্রদত্ত একের চেয়ে বড় বা সমান হয়। আসুন নীচে উভয়ের কিছু উদাহরণ লক্ষ্য করি।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &lt;= "2021-11-15";
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
| id | name                       | published_date | description                                          | category           |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+
|  1 | Android Security Internals | 2014-10-14     | An In-Depth Guide to Android's Security Architecture | Defensive Security |
|  3 | Car Hacker's Handbook      | 2016-02-25     | A Guide for the Penetration Tester                   | Offensive Security |
|  5 | Ethical Hacking            | 2021-11-02     | A Hands-on Introduction to Breaking In               | Offensive Security |
+----+----------------------------+----------------+------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query বই ফেরত দেয় <b>প্রকাশিত</b><b>বা আগে</b><b>15 নভেম্বর, 2021</b>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT *
    FROM books
    WHERE published_date &gt;= "2021-11-02";
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
| id | name                      | published_date | description                                            | category           |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+
|  2 | Bug Bounty Bootcamp       | 2021-11-16     | The Guide to Finding and Reporting Web Vulnerabilities | Offensive Security |
|  4 | Designing Secure Software | 2021-12-21     | A Guide for Developers                                 | Defensive Security |
|  5 | Ethical Hacking           | 2021-11-02     | A Hands-on Introduction to Breaking In                 | Offensive Security |
+----+---------------------------+----------------+--------------------------------------------------------+--------------------+

3 rows in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query বইগুলি ফেরত দেয় যা ছিল৷ <b>2 নভেম্বর, 2021-এ বা তার পরে প্রকাশিত</b>.</p></div>

## ফাংশন

<div><p>ডেটা নিয়ে কাজ করার সময়, ফাংশনগুলি আমাদের queries এবং অপারেশনগুলিকে স্ট্রীমলাইন করতে এবং ডেটা ম্যানিপুলেট করতে সাহায্য করতে পারে। এর পরে এই ফাংশন কিছু অন্বেষণ করা যাক.</p><p><span>স্ট্রিং ফাংশন</span></p><p>স্ট্রিং ফাংশন একটি স্ট্রিং এর উপর ক্রিয়াকলাপ সম্পাদন করে, এটির সাথে সম্পর্কিত একটি মান প্রদান করে।</p><p><span>CONCAT() Function</span></p><p>এই function দুই বা ততোধিক স্ট্রিং একসাথে যোগ করতে ব্যবহৃত হয়। এটি বিভিন্ন columns থেকে পাঠ্য একত্রিত করা দরকারী।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT CONCAT(name, " is a type of ", category, " book.") AS book_info FROM books;
+------------------------------------------------------------------+
| book_info                                                         |
+------------------------------------------------------------------+
| Android Security Internals is a type of Defensive Security book. |
| Bug Bounty Bootcamp is a type of Offensive Security book.        |
| Car Hacker's Handbook is a type of Offensive Security book.      |
| Designing Secure Software is a type of Defensive Security book.  |
| Ethical Hacking is a type of Offensive Security book.            |
+------------------------------------------------------------------+

5 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>এই query কে সংযুক্ত করে <b>নাম</b> এবং <b>বিভাগ</b> columns থেকে <b>বই</b> table একটি একক নামে <b>বইয়ের_তথ্য</b>.</p><p><span>GROUP_CONCAT() Function</span></p><p>এই function আমাদেরকে একাধিক rows থেকে একটি field-এ ডেটা সংযুক্ত করতে সাহায্য করতে পারে। এর ব্যবহারের একটি উদাহরণ অন্বেষণ করা যাক।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT category, GROUP_CONCAT(name SEPARATOR ", ") AS books
    FROM books
    GROUP BY category;
+--------------------+-------------------------------------------------------------+
| category           | books                                                       |
+--------------------+-------------------------------------------------------------+
| Defensive Security | Android Security Internals, Designing Secure Software       |
| Offensive Security | Bug Bounty Bootcamp, Car Hacker's Handbook, Ethical Hacking |
+--------------------+-------------------------------------------------------------+

2 rows in set (0.01 sec)
</span></code></pre></div></div><br/><p>উপরের query গ্রুপগুলি <b>বই</b> দ্বারা <b>বিভাগ</b> এবং প্রতিটি বিভাগের মধ্যে বইয়ের শিরোনামগুলিকে a তে সংযুক্ত করে <b>একক স্ট্রিং</b>.</p><p><span>SUBSTRING() Function</span></p><p>এই function একটি query এর মধ্যে একটি স্ট্রিং থেকে একটি সাবস্ট্রিং পুনরুদ্ধার করবে, একটি নির্ধারিত অবস্থান থেকে শুরু করে৷ এই সাবস্ট্রিং এর দৈর্ঘ্যও নির্দিষ্ট করা যেতে পারে।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT SUBSTRING(published_date, 1, 4) AS published_year FROM books;
+----------------+
| published_year |
+----------------+
| 2014           |
| 2021           |
| 2016           |
| 2021           |
| 2021           |
+----------------+

5 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>উপরের query-এ, আমরা লক্ষ্য করতে পারি কিভাবে এটি প্রথমটি বের করে <b>চার</b> থেকে অক্ষর <b>প্রকাশিত_তারিখ</b> column এবং এগুলি সংরক্ষণ করে <b>প্রকাশিত_বছর</b> column.</p><p><span>LENGTH() Function</span></p><p>এই function একটি স্ট্রিং-এ অক্ষরের সংখ্যা প্রদান করে। এর মধ্যে রয়েছে স্পেস এবং বিরাম চিহ্ন। আমরা নীচে একটি উদাহরণ খুঁজে পেতে পারেন.<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT LENGTH(name) AS name_length FROM books;
+-------------+
| name_length |
+-------------+
|          26 |
|          19 |
|          21 |
|          25 |
|          15 |
+-------------+

5 rows in set (0.00 sec)  
</span></code></pre></div></div><br/><p>আমরা উপরে লক্ষ্য করতে পারি, query এর মধ্যে স্ট্রিংটির দৈর্ঘ্য গণনা করে <b>নাম</b> column এবং এটিকে একটি column নামে সংরক্ষণ করে <b>নাম_দৈর্ঘ্য</b>.</p><p><span>সামগ্রিক ফাংশন</span></p><p>এই ফাংশনগুলি query-এ একটি নির্দিষ্ট মানদণ্ডের মধ্যে একাধিক rows এর মানকে একত্রিত করে; এটি একটি ফলাফলে একাধিক মান একত্রিত করতে পারে।</p><p><span>COUNT() Function</span></p><p>এই function একটি এক্সপ্রেশনের মধ্যে records সংখ্যা প্রদান করে, যেমন নীচের উদাহরণটি দেখায়।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT COUNT(*) AS total_books FROM books;
+-------------+
| total_books |
+-------------+
|           5 |
+-------------+

1 row in set (0.01 sec)
</span></code></pre></div></div><br/><p>উপরের এই query মোট rows সংখ্যা গণনা করে <b>বই</b> table. ফলাফল হল <b>5</b>, যেহেতু table বইগুলিতে পাঁচটি বই রয়েছে এবং এটি সংরক্ষিত আছে <b>মোট_বই</b> column.</p><p><span>SUM() Function</span></p><p>এই function একটি নির্ধারিত column এর সমস্ত মান (NULL নয়) যোগ করে৷</p><p><b>দ্রষ্টব্য:</b> এই query চালানোর কোন প্রয়োজন নেই। এই শুধুমাত্র উদাহরণ উদ্দেশ্যে.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT SUM(price) AS total_price FROM books;
+-------------+
| total_price |
+-------------+
|      249.95 |
+-------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query এর মোট যোগফল গণনা করে <b>মূল্য</b> column. ফলাফল column-এ সমস্ত বইয়ের সামগ্রিক মূল্য প্রদান করে <b>মোট_মূল্য</b>.</p><p><span>MAX() Function</span></p><p>এই function একটি এক্সপ্রেশনে প্রদত্ত column এর মধ্যে সর্বাধিক মান গণনা করে।<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT MAX(published_date) AS latest_book FROM books;
+-------------+
| latest_book |
+-------------+
| 2021-12-21  |
+-------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query থেকে সর্বশেষ প্রকাশনার (সর্বোচ্চ মান) তারিখ পুনরুদ্ধার করে <b>বই</b> table. ফলাফল <b>2021-12-21</b> column এ সংরক্ষণ করা হয় <b>সর্বশেষ_বই</b>.</p><p><span>MIN() Function</span></p><p>এই function একটি অভিব্যক্তিতে একটি প্রদত্ত column এর মধ্যে সর্বনিম্ন মান গণনা করে৷<br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">mysql&gt; SELECT MIN(published_date) AS earliest_book FROM books;
+---------------+
| earliest_book |
+---------------+
| 2014-10-14    |
+---------------+

1 row in set (0.00 sec)
</span></code></pre></div></div><br/><p>উপরের query থেকে প্রথমতম প্রকাশনার (ন্যূনতম মান) তারিখ পুনরুদ্ধার করে <b>বই</b> table. ফলাফল <b>2014-10-14</b> এ সংরক্ষণ করা হয় <b>প্রারম্ভিক_বই</b> column.<br/></p></div>

## উপসংহার

<div><h3><span>উপসংহার</span></h3><p>SQL মৌলিক বিষয়গুলি সম্পূর্ণ করার জন্য অভিনন্দন! এই কক্ষটি আশা করি আপনাকে কম্পিউটিংয়ে ডেটাবেসের গুরুত্ব শিখিয়েছে; অনেকগুলি ব্যবহারের ক্ষেত্রে (যা আমরা আমাদের দৈনন্দিন জীবনে প্রায়শই যোগাযোগ করি), যদি আপনি cyber security-এ ক্যারিয়ার গড়তে চান তবে মৌলিক বিষয়গুলি শেখা আবশ্যক৷ জিনিসগুলিকে বৃত্তাকার করতে, আসুন এই ঘরে যা কিছু আচ্ছাদিত ছিল তার সংক্ষিপ্তসার করা যাক:</p><ul><li><b>ডাটাবেস</b> সংগঠিত ডেটা বা তথ্যের সংগ্রহ যা সহজেই অ্যাক্সেসযোগ্য এবং ম্যানিপুলেট বা বিশ্লেষণ করা যেতে পারে।</li><li>ডাটাবেস দুটি প্রাথমিক ধরনের হয় <b>রিলেশনাল ডাটাবেস</b> (স্ট্রাকচার্ড ডেটা সঞ্চয় করতে ব্যবহৃত) এবং <b>সম্পর্কহীন ডাটাবেস</b> (একটি নন-টেবুলার বিন্যাসে ডেটা সঞ্চয় করতে ব্যবহৃত)।</li><li>রিলেশনাল ডাটাবেস গঠিত হয় <b>টেবিল, columns এবং rows</b>. <b>প্রাথমিক কী</b> নিশ্চিত করতে পারে একটি record একটি table এর মধ্যে অনন্য, এবং <b>বিদেশী কী</b> দুটি (বা ততোধিক) টেবিলের মধ্যে সম্পর্ক/সংযোগ করার অনুমতি দিতে পারে।</li><li><b>SQL</b> একটি সহজে শেখার প্রোগ্রামিং ভাষা যা রিলেশনাল ডাটাবেসের সাথে যোগাযোগ করতে ব্যবহার করা যেতে পারে।</li><li><b>Database এবং Table বিবৃতি</b> ডাটাবেস এবং টেবিল তৈরি/নিপুণ করতে ব্যবহার করা যেতে পারে।</li><li>CRUD অপারেশন (<b>INSERT, SELECT, UPDATE</b> এবং <b>DELETE</b>) একটি database ডেটা পরিচালনা করতে ব্যবহার করা যেতে পারে।</li><li>SQL এ, আমরা ব্যবহার করতে পারি <b>ধারা</b> কীভাবে ডেটা পুনরুদ্ধার করা, ফিল্টার করা, সাজানো বা গোষ্ঠীবদ্ধ করা উচিত তা নির্ধারণ করতে।</li><li>এর দক্ষ ব্যবহার <b>অপারেটর</b> এবং <b>ফাংশন</b> SQL-এ ডেটা ফিল্টার এবং ম্যানিপুলেট করতে আমাদের সাহায্য করতে পারে।</li></ul><p>যে এই রুম আপ মোড়ানো. রুম সম্পূর্ণ করতে নীচের button ক্লিক করুন!</p></div>
