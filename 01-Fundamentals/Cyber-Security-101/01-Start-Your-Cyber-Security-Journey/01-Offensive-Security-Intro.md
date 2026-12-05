# Offensive Security Intro

## Think like a Hacker!

<div><p>Offensive Security is about thinking like an attacker to find weaknesses before real hackers do.</p><p>In this room, you'll hack your first website in a safe and legal environment to see how ethical hackers operate.</p></div>

## Starting the Lab

<p>This room uses a virtual desktop to simulate a real system. A browser will automatically open, displaying FakeBank, a fake banking application. This is what you will be targeting.</p>

## Find Hidden Pages

<div><h2>Goal</h2><p>Find a weakness in the FakeBank application. One common mistake is leaving hidden pages accessible.</p><h2>Open the Terminal</h2><p>Open the terminal on the machine. You will be using this to run your first hacking tool, <code>dirbuster</code>. The terminal icon looks like this:</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5de96d9ca744773ea7ef8c00/room-content/5de96d9ca744773ea7ef8c00-1785424083891.png"/></p><p>Let's launch the terminal by clicking the green button below:</p><h2>Finding Hidden Pages</h2><p>To find hidden pages using Dirbuster, we will use <code>dirb</code> and the URL that we wish to search:</p><div class="code-block-shell"><pre class="language-bash"><code class="language-bash">dirb http://fakebank.local</code></pre></div><p>Any lines from the output that start with <code>+</code> are pages that have been found. Dirb will find two URLs.</p></div>

## Attack the Admin Page

<div><p>You should now have found a hidden admin panel that lets you add money to your account.</p><p>To open this URL in the browser of the simulated desktop:</p><div><img src="https://cdn-images.tryhackme.com/user-uploads/5de96d9ca744773ea7ef8c00/room-content/5de96d9ca744773ea7ef8c00-1785424135287.png"/>Add the following: <code>/bank-transfer</code> to the URL in the browser.
<p></p></div><p>Use your account number <strong>8881</strong> and deposit <strong>$2000</strong> (or more). After depositing, return to your account page and confirm the balance is now positive.</p></div>
