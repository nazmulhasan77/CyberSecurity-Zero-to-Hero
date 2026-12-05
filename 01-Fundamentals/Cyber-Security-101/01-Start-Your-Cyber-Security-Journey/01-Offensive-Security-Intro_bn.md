# Offensive Security পরিচিতি

## Hacker-এর মতো চিন্তা করুন!

<div><p>Offensive Security-তে একজন আক্রমণকারীর মতো চিন্তা করে প্রকৃত hacker-দের আগে দুর্বলতা খুঁজে বের করা হয়।</p><p>এই ল্যাবে আপনি নিরাপদ ও বৈধ পরিবেশে আপনার প্রথম website হ্যাক করবেন এবং ethical hacker-রা কীভাবে কাজ করেন তা দেখবেন।</p></div>

## ল্যাব শুরু করা

<p>এই ল্যাবে একটি বাস্তব system অনুকরণ করতে virtual desktop ব্যবহার করা হয়। একটি browser স্বয়ংক্রিয়ভাবে খুলে FakeBank নামে একটি কৃত্রিম banking application দেখাবে। এটিই হবে আপনার লক্ষ্য।</p>

## লুকানো পৃষ্ঠা খুঁজে বের করুন

<div><h2>লক্ষ্য</h2><p>FakeBank application-এ একটি দুর্বলতা খুঁজে বের করুন। লুকানো পৃষ্ঠাগুলো সবার জন্য উন্মুক্ত রাখা একটি সাধারণ ভুল।</p><h2>Terminal খুলুন</h2><p>মেশিনে terminal খুলুন। এটি দিয়ে আপনি আপনার প্রথম hacking tool, <code>dirbuster</code> চালাবেন। terminal-এর icon দেখতে এমন:</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5de96d9ca744773ea7ef8c00/room-content/5de96d9ca744773ea7ef8c00-1785424083891.png"/></p><p>নিচের সবুজ button-এ ক্লিক করে terminal চালু করুন:</p><h2>লুকানো পৃষ্ঠা খুঁজে বের করা</h2><p>Dirbuster দিয়ে লুকানো পৃষ্ঠা খুঁজতে আমরা <code>dirb</code> এবং যে URL-এ অনুসন্ধান করতে চাই সেটি ব্যবহার করব:</p><div class="code-block-shell"><pre class="language-bash"><code class="language-bash">dirb http://fakebank.local</code></pre></div><p>output-এর যেসব লাইন <code>+</code> দিয়ে শুরু হয়েছে, সেগুলো খুঁজে পাওয়া পৃষ্ঠা নির্দেশ করে। Dirb দুটি URL খুঁজে পাবে।</p></div>

## Admin পৃষ্ঠায় আক্রমণ করুন

<div><p>এতক্ষণে আপনার একটি লুকানো admin panel খুঁজে পাওয়ার কথা, যেটি দিয়ে আপনি আপনার account-এ টাকা যোগ করতে পারবেন।</p><p>simulated desktop-এর browser-এ URL-টি খুলতে:</p><div><img src="https://cdn-images.tryhackme.com/user-uploads/5de96d9ca744773ea7ef8c00/room-content/5de96d9ca744773ea7ef8c00-1785424135287.png"/>browser-এর URL-এর সঙ্গে নিচের অংশটি যোগ করুন: <code>/bank-transfer</code>
<p></p></div><p>আপনার account নম্বর <strong>8881</strong> ব্যবহার করে <strong>$2000</strong> (অথবা আরও বেশি) জমা দিন। জমা দেওয়ার পর আপনার account পৃষ্ঠায় ফিরে গিয়ে নিশ্চিত করুন যে balance এখন ধনাত্মক।</p></div>
