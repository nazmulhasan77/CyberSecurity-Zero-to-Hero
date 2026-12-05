# Burp Suite: The Basics

## Introduction

<div><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/tRbpdgvYckegVIbrSonDcA/embed"></iframe></p><h4>Welcome to Burp Suite Basics!</h4><p>This particular room aims to understand the basics of the Burp Suite web application security testing framework. Our focus will revolve around the
following key aspects:</p><ol><li>A thorough introduction to Burp Suite.</li><li>A comprehensive overview of the various tools available within the
framework.</li><li>Detailed guidance on the process of installing Burp Suite on your
system.</li><li>Navigating and configuring Burp Suite.</li></ol><p>We will also introduce the core of the Burp Suite framework,
which is the Burp Proxy. It is important to note that this room
primarily serves as a foundational resource for acquiring knowledge
about Burp Suite. Subsequent rooms in the Burp module will adopt a more
practical approach. Thus, this room will contain a greater emphasis on
theoretical content. If you have not yet utilised Burp Suite, it is
recommended to carefully read the provided information and actively
engage with the tool. Experimentation is essential for grasping the
fundamentals of this framework. Combining the information presented here
with hands-on exploration will establish a strong foundation for
utilising the framework. This will significantly assist you in future
rooms.</p></div>

## What is Burp Suite

<div><p>In essence, Burp Suite is a Java-based framework designed to serve as
a comprehensive solution for conducting web application penetration
testing. It has become the industry standard tool for hands-on security
assessments of web and mobile applications, including those that rely on <b>a</b>pplication <b>p</b>rogramming <b>i</b>nterface<b>s</b> (APIs).</p><p>Simply put, Burp Suite captures and enables manipulation of all the HTTP/HTTPS traffic between a browser and a web server. This fundamental
capability forms the backbone of the framework. By intercepting
requests, users have the flexibility to route them to various components
within the Burp Suite framework, which we will explore in upcoming
sections. The ability to intercept, view, and modify web requests before
they reach the target server or even manipulate responses before they
are received by our browser makes Burp Suite an invaluable tool for
manual web application testing.</p><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/8_KScxb7P06FlGW3VpnEGA/embed"></iframe></p><p>Burp Suite is available in different editions. For our purposes, we
will focus on the <strong>Burp Suite Community Edition</strong>, which
is freely accessible for non-commercial use within legal boundaries.
However, it's worth noting that Burp Suite also offers Professional and
Enterprise editions, which come with advanced features and require licensing:</p><ol><li><p><strong>Burp Suite Professional</strong> is an unrestricted
version of Burp Suite Community. It comes with features such as:</p><ul><li>An automated vulnerability scanner.</li><li>A fuzzer/brute-forcer that isn't rate limited.</li><li>Saving projects for future use and report generation.</li><li>A built-in API to allow integration with other tools.</li><li>Unrestricted access to add new extensions for greater
functionality.</li><li>Access to the Burp Suite Collaborator (effectively providing a
unique request catcher self-hosted or running on a Portswigger-owned
server).</li></ul><br/><p>In short, Burp Suite Professional is a highly potent tool, making it
a preferred choice for professionals in the field.</p></li><li><p><strong>Burp Suite Enterprise</strong>, in contrast to the
community and professional editions, is primarily utilized for continuous scanning. It features an automated scanner that
periodically scans web applications for vulnerabilities, similar to how
tools like Nessus perform automated infrastructure scanning. Unlike the
other editions, which allow manual attacks from a local machine, Burp
Suite Enterprise resides on a server and constantly scans the target web
applications for potential vulnerabilities.</p><p><img alt="Preview of Burp Suite Enterprise" src="https://cdn-images.tryhackme.com/user-uploads/645b19f5d5848d004ab9c9e2/room-content/6b7cdf06b365b6908c41525e8efb86e0.png"/></p></li></ol><p>Due to requiring a license for the Professional and Enterprise editions, we will focus on the core feature set provided by the Burp Suite Community Edition.</p><p><b>Note:</b> The provided demonstrations utilize Burp Suite for Windows. However, the functionality remains consistent with the version installed
on the AttackBox.</p></div>

## Features of Burp Community

<div><p>Although Burp Suite Community offers a more limited feature set
compared to the Professional edition, it still provides an impressive
array of tools that are highly valuable for web application testing.
Let's explore some of the key features:</p><ul><li><strong>Proxy</strong>: The Burp Proxy is the most renowned aspect
of Burp Suite. It enables interception and modification of requests and
responses while interacting with web applications.</li><li><strong>Repeater</strong>: Another well-known feature. <a href="#">Repeater</a> allows
for capturing, modifying, and resending the same request multiple times.
This functionality is particularly useful when crafting payloads through
trial and error (e.g., in SQLi - Structured Query Language Injection) or
testing the functionality of an endpoint for vulnerabilities.</li><li><strong>Intruder</strong>: Despite rate limitations in Burp Suite
Community, <a href="#">Intruder</a> allows
for spraying endpoints with requests. It is commonly utilized for
brute-force attacks or fuzzing endpoints.</li><li><strong>Decoder</strong>: <a href="#">Decoder</a> offers a
valuable service for data transformation. It can decode captured
information or encode payloads before sending them to the target. While
alternative services exist for this purpose, leveraging Decoder within
Burp Suite can be highly efficient.</li><li><strong>Comparer</strong>: As the name suggests, <a href="#">Comparer</a> enables the comparison of two pieces of data at either the word or byte level. While
not exclusive to Burp Suite, the ability to send potentially large data
segments directly to a comparison tool with a single keyboard shortcut
significantly accelerates the process.</li><li><strong>Sequencer</strong>: <a href="#">Sequencer</a> is typically
employed when assessing the randomness of tokens, such as session cookie
values or other supposedly randomly generated data. If the algorithm
used for generating these values lacks secure randomness, it can expose
avenues for devastating attacks.</li></ul><p>Beyond the built-in features, the Java codebase of Burp Suite
facilitates the development of extensions to enhance the framework's
functionality. These extensions can be written in Java, Python (using
the Java Jython interpreter), or Ruby (using the Java JRuby
interpreter). The <b>Burp Suite Extender</b> module allows for quick and easy
loading of extensions into the framework, while the marketplace, known
as the <strong>BApp Store</strong>, enables downloading of third-party
modules. While certain extensions may require a professional license for
integration, there are still a considerable number of extensions
available for Burp Community. For instance, the <b>Logger++</b> module can
extend the built-in logging functionality of Burp Suite.</p></div>

## Installation

<div><p>Burp Suite is one of those tools that is very useful to have around,
whether for web or mobile application assessments, pentesting, bug
bounty hunting, or even debugging features in web app development.
Here's a guide on installing Burp Suite on different platforms:</p><p><strong>Note:</strong> If you use the AttackBox, Burp Suite is
already installed, so you can skip this step.</p><h4>Downloads</h4><p>To download the latest version of Burp Suite for other systems, you
may click this <a href="https://portswigger.net/burp/releases/">button</a> to go to their
download page.</p><p><strong>Kali Linux:</strong> Burp Suite comes pre-installed with Kali
Linux. In case it is missing on your Kali installation, you can easily
install it from the Kali apt repositories.</p><p><strong>Linux, macOS, and Windows:</strong> For other operating
systems, PortSwigger provides dedicated installers for Burp Suite
Community and Burp Suite Professional on the Burp Suite downloads page.
Choose your operating system from the dropdown menu and select <b>Burp
Suite Community Edition</b>. Then, click the <b>Download</b> button to initiate the
download.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/645b19f5d5848d004ab9c9e2/room-content/cf27fb99c50eb3c2784212d4f56a7b82.png"/></p><h4>Installation</h4><p>Install Burp Suite using the appropriate method for your operating
system. On Windows, run the executable file, while on Linux, execute the
script from the terminal (with or without sudo). If you choose not to
use <code>sudo</code> during installation on Linux, Burp Suite will be
installed in your home directory at
<code>~/BurpSuiteCommunity/BurpSuiteCommunity</code> and will not be
added to your <code>PATH</code>.</p><p>The installation wizard provides clear instructions, and it is
generally safe to accept the default settings. However, it is always
recommended to review the installer carefully.</p><p>With Burp Suite successfully installed, you can now launch the
application. In the next task, we will explore the initial setup and
configuration.</p></div>

## The Dashboard

<div><p>You may use the pre-installed Burp Suite Community Edition in our AttackBox. To launch the AttackBox, click the <b>Start AttackBox </b>button at the top of this page.</p><p>Once you launch Burp Suite and accept the terms and conditions, you
will be prompted to select a project type. In Burp Suite Community, the
options are limited, and you can simply click <b>Next</b> to proceed.</p><p>The next window allows you to choose the configuration for Burp
Suite. It is generally recommended to keep the default settings, which
are suitable for most situations. Click <b>Start Burp</b> to open the main
Burp Suite interface.</p><p>Upon opening Burp Suite for the first time, you might encounter a
screen with training options. It is highly recommended to go through
these training materials when you have the time.</p><p>If you don't see the training screen (or in subsequent sessions), you
will be presented with the Burp Dashboard, which may seem overwhelming
at first. However, it will soon become familiar.</p><p>The Burp Dashboard is divided into four quadrants, as labelled in
counter-clockwise order starting from the top left:</p><p><img alt="Showing the different quadrants in the dashboard" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/11202e4c73faa30a757f1439b63b85c6.png"/></p><ol><li><p><strong>Tasks</strong>: The Tasks menu allows you to define
background tasks that Burp Suite will perform while you use the
application. In Burp Suite Community, the default “Live Passive Crawl”
task, which automatically logs the pages visited, is sufficient for our
purposes in this module. Burp Suite Professional offers additional
features like on-demand scans.</p></li><li><p><strong>Event log</strong>: The Event log provides information
about the actions performed by Burp Suite, such as starting the proxy,
as well as details about connections made through Burp.</p></li><li><p><strong>Issue Activity</strong>: This section is specific to Burp
Suite Professional. It displays the vulnerabilities identified by the
automated scanner, ranked by severity and filterable based on the
certainty of the vulnerability.</p></li><li><p><strong>Advisory</strong>: The Advisory section provides more
detailed information about the identified vulnerabilities, including
references and suggested remediations. This information can be exported
into a report. In Burp Suite Community, this section may not show any
vulnerabilities.</p></li></ol><p>Throughout the various tabs and windows of Burp Suite, you will
notice question mark icons (<img alt="question mark icon" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/93d5f88c31c7e99d65fda7425a572406.png"/>).</p><p>Clicking on these icons opens a new window with helpful information
specific to that section. These help icons are invaluable when you need
assistance or clarification on a particular feature, so make sure to
utilise them effectively.</p><p><img alt="Help menu when the question mark logo is clicked" src="https://cdn-images.tryhackme.com/user-uploads/645b19f5d5848d004ab9c9e2/room-content/a68c56aa12934f1fa68758f086a0df3a.png"/></p><p>By exploring the different tabs and functionalities of Burp Suite,
you will gradually become familiar with its capabilities.</p></div>

## Navigation

<div><p>In Burp Suite, the default navigation is primarily done through the
top menu bars, which allow you to switch between modules and access
various sub-tabs within each module. The sub-tabs appear in a second
menu bar directly below the main menu bar.</p><p>Here's how the navigation works:</p><ol><li><p><strong>Module Selection</strong>: The top row of the menu bar
displays the available modules in Burp Suite. You can click on each
module to switch between them. For example, the Burp Proxy module is selected in the image below.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/cb50d9d010fd277b7ce2c9acf2481125.png"/></p></li><li><p><strong>Sub-Tabs</strong>: If a selected module has multiple
sub-tabs, they can be accessed through the second menu bar that appears
directly below the main menu bar. These sub-tabs often contain
module-specific settings and options. For example, in the image above, the
Proxy Intercept sub-tab is selected within the Burp Proxy module.</p></li><li><p><strong>Detaching Tabs</strong>: If you prefer to view multiple
tabs separately, you can detach them into separate windows. To do this, go to the <b>Window </b>option in the application menu above the <b>Module Selection</b> bar. From there, choose the "Detach" option, and the selected tab
will open in a separate window. The detached tabs can be reattached
using the same method.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/87c7b704d11abbed8e059a0d33672613.png"/></p></li></ol><p>Burp Suite also provides keyboard shortcuts for quick navigation to
key tabs. By default, the following shortcuts are available:</p><div class="table-scroll-wrapper"><table class="table table-bordered"><thead><tr><th>Shortcut</th><th>Tab</th></tr></thead><tbody><tr><td><code>Ctrl + Shift + D</code></td><td>Dashboard</td></tr><tr><td><code>Ctrl + Shift + T</code></td><td>Target tab</td></tr><tr><td><code>Ctrl + Shift + P</code></td><td>Proxy tab</td></tr><tr><td><code>Ctrl + Shift + I</code></td><td>Intruder tab</td></tr><tr><td><code>Ctrl + Shift + R</code></td><td>Repeater tab</td></tr></tbody></table></div></div>

## Options

<div><p>Before diving into the Burp Proxy, let's explore the available
options for configuring Burp Suite. There are two types of settings:
Global settings (also known as User settings) and Project settings.</p><ul><li><p><strong>Global Settings</strong>: These settings affect the
entire Burp Suite installation and are applied every time you start the
application. They provide a baseline configuration for your Burp Suite
environment.</p></li><li><p><strong>Project Settings</strong>: These settings are specific to
the current project and apply only during the session. However, please
note that Burp Suite Community Edition does not support saving projects,
so any project-specific options will be lost when you close Burp.</p><p>To access the settings, click on the <b>Settings</b> button in the top
navigation bar. This will open a separate settings window.</p><p><img alt="Settings button to open the separate settings window" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/40a3ea01d6eadc91d98499c3f921c90f.png"/></p><p>Below is the image showing the separate settings window.</p><p><img alt="Separate settings window" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/8a6df0ac968a5c33e91903b350253b6b.png"/></p></li></ul><p>In the Settings window, you will find a menu on the left-hand side.
This menu allows you to switch between different types of settings,
including:</p><ol><li><strong>Search</strong>: Enables searching for specific settings
using keywords.</li><li><b>Type filter</b>: Filters the settings for <b>User </b>and <b>Project</b> options.
<ul><li><strong>User settings</strong>: Shows settings that affect the
entire Burp Suite installation.</li><li><strong>Project settings</strong>: Displays settings specific to the
current project.</li></ul></li><li><strong>Categories</strong>: Allows selecting settings by
category.</li></ol><p><img alt="Project settings button" src="https://cdn-images.tryhackme.com/user-uploads/645b19f5d5848d004ab9c9e2/room-content/04cf1a4164616772d9495a3ee2bfd10a.png"/><br/></p><ol></ol><p></p><p>It's worth noting that many tools within Burp Suite provide shortcuts
to specific categories of settings. For example, the <b>Proxy </b>module includes
a <b>Proxy settings</b> button that opens the settings window directly to the
relevant proxy section.</p><p><img alt="Proxy settings button that opens the settings window directly to the
relevant proxy section" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/09211709d4034aa42ce403780ca12ba0.png"/></p><p>The search feature on the settings page is a valuable addition,
allowing you to quickly search for settings using keywords.</p><p>Take some time to familiarise yourself with the range of configurable
options in Burp Suite. Once you are comfortable, you can proceed with
the exercises related to configuring Burp Suite settings.</p></div>

## Introduction to the Burp Proxy

<div><p>The Burp Proxy is a fundamental and crucial tool within Burp Suite.
It enables the capture of requests and responses between the user and
the target web server. This intercepted traffic can be manipulated, sent
to other tools for further processing, or explicitly allowed to continue
to its destination.</p><h4>Key Points to Understand About the Burp Proxy</h4><ul><li><p><strong>Intercepting Requests:</strong> When requests are made
through the Burp Proxy, they are intercepted and held back from reaching
the target server. The requests appear in the Proxy tab, allowing for
further actions such as forwarding, dropping, editing, or sending them
to other Burp modules. <span>To disable the intercept and allow requests to pass through the proxy without interruption, click the</span><code>Intercept is on</code><span>button.</span></p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/73989984d0985412a3405ea1d6f8d171.png"/></p></li><li><p><strong>Taking Control:</strong> The ability to intercept
requests empowers testers to gain complete control over web traffic,
making it invaluable for testing web applications.</p></li><li><p><strong>Capture and Logging:</strong> Burp Suite captures and
logs requests made through the proxy by default, even when the
interception is turned off. This logging functionality can be helpful
for later analysis and review of prior requests.</p></li><li><p><strong>WebSocket Support:</strong> Burp Suite also captures and
logs WebSocket communication, providing additional assistance when
analysing web applications.</p></li><li><p><strong>Logs and History:</strong> The captured requests can be
viewed in the <b>HTTP history</b> and <b>WebSockets history</b> sub-tabs, allowing
for retrospective analysis and sending the requests to other Burp
modules as needed.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/8d5388b41dc847d2af38acf7ef4b116c.png"/></p><p>Proxy-specific options can be accessed by clicking the <b>Proxy settings</b> button. These options provide extensive
control over the Proxy’s behaviour and functionality. Familiarise yourself with these options to optimize your Burp Proxy usage.</p></li></ul><h4>Some Notable Features in the Proxy Settings</h4><ul><li><p><strong>Response Interception:</strong> By default, the proxy
does not intercept server responses unless explicitly requested on a
per-request basis. The "Intercept responses based on the following
rules" checkbox, along with the defined rules, allows for a more flexible
response interception.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/e24fd91064186b78014d6afd773d60f3.png"/></p></li><li><p><strong>Match and Replace:</strong> The "Match and Replace" section in the <b>Proxy settings</b> enables the use of regular expressions (regex)
to modify incoming and outgoing requests. This feature allows for
dynamic changes, such as modifying the user agent or manipulating
cookies.</p></li></ul><p>Take the time to explore and experiment with the Proxy options, as
this will enhance your understanding and proficiency with the tool.</p></div>

## Connecting through the Proxy (FoxyProxy)

<div><p>Start the machine by clicking the <b>Start Lab Machine</b> button below.</p><p>To use the Burp Suite Proxy, we need to configure our local web browser
to redirect traffic through Burp Suite. In this task, we will focus on
configuring the proxy using the FoxyProxy extension in Firefox.</p><p>Please note that the instructions provided are specific to Firefox.
If you are using a different browser, you may need to find alternative
methods or use the CyberLab AttackBox.</p><p>Here are the steps to configure the Burp Suite Proxy with
FoxyProxy:</p><ol><li><p><strong>Install FoxyProxy:</strong> Download and install the <a href="https://addons.mozilla.org/en-US/firefox/addon/foxyproxy-basic/">FoxyProxy Basic extension</a>.</p><p><strong>Note: FoxyProxy is already installed on the
AttackBox.</strong></p></li><li><p><strong>Access FoxyProxy Options:</strong> Once installed, a
button will appear at the top right of the Firefox browser. Click on the FoxyProxy button to access the FoxyProxy options pop-up.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/fee3f150ebb4d9301023188fddc0458a.png"/></p></li><li><p><strong>Create Burp Proxy Configuration:</strong> In the FoxyProxy options pop-up, click the <b>Options</b> button. This will open a new browser tab with the FoxyProxy configurations. Click the <b>Add </b>button to create a new proxy configuration.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/5a73425b5de3395c5db2962b9d613506.png"/></p></li><li><p><b>Add Proxy Details:</b> On the "Add Proxy" page, fill in the following values:</p><ul><li>Title: <code>Burp</code> (or any preferred name)</li><li>Proxy IP: <code>127.0.0.1</code></li><li>Port: <code>8080</code></li></ul><br/><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/b2d6f2b724f123070ca434bf2759df91.png"/></p></li><li><p><strong>Save Configuration:</strong> Click <b>Save </b>to save the Burp Proxy configuration.</p></li><li><p><strong>Activate Proxy Configuration:</strong> Click on the
FoxyProxy icon at the top-right of the Firefox browser and select the <code>Burp</code>
configuration. This will redirect your browser traffic through
<code>127.0.0.1:8080</code>. Note that Burp Suite must be running for
your browser to make requests when this configuration is activated.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/20f5e9db304d164b57c7f7d89fabc63a.png"/></p></li><li><p><strong>Enable Proxy Intercept in Burp Suite:</strong> Switch to
Burp Suite and ensure that Intercept is turned on in the <b>Proxy</b>
tab.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/645b19f5d5848d004ab9c9e2/room-content/9e0f6f47486737deff0e16c4e066120f.png"/><br/></p></li><li><p><strong>Test the Proxy:</strong> Open Firefox and try accessing a
website, such as the homepage for <code>http://MACHINE_IP/</code>. Your
browser will hang, and the proxy will populate with the HTTP request.
Congratulations, you have successfully intercepted your first
request!</p></li></ol><p><strong>Remember the following:</strong></p><ul><li>When the proxy configuration is active, and the intercept is switched
on in Burp Suite, your browser will hang whenever you make a
request.</li><li>Be cautious not to leave the intercept switched on unintentionally,
as it can prevent your browser from making any requests.</li><li>Right-clicking on a request in Burp Suite allows you to perform
various actions, such as forwarding, dropping, sending to other tools,
or selecting options from the right-click menu.</li></ul><p>Take note of these details as you begin using the Burp Suite
Proxy.</p><p><strong>Note:</strong> Consider closing the other tabs in the
AttackBox browser before enabling interception, as you will receive
some WebSocket requests instead of request from the target VM.</p></div>

## Site Map and Issue Definitions

<div><p>The <strong>Target</strong> tab in Burp Suite provides more than just
control over the scope of our testing. It consists of three
sub-tabs:</p><ol><li><p><strong>Site map</strong>: This sub-tab allows us to map out the
web applications we are targeting in a tree structure. Every page that
we visit while the proxy is active will be displayed on the site map.
This feature enables us to automatically generate a site map by simply
browsing the web application. In Burp Suite Professional, we can also
use the site map to perform automated crawling of the target, exploring
links between pages and mapping out as much of the site as possible.
Even with Burp Suite Community, we can still utilize the site map to
accumulate data during our initial enumeration steps. It is particularly
useful for mapping out APIs, as any API endpoints accessed by the web
application will be captured in the site map.</p></li><li><p><strong>Issue definitions</strong>: Although Burp Community does
not include the full vulnerability scanning functionality available in
Burp Suite Professional, we still have access to a list of all the
vulnerabilities that the scanner looks for. The <b>Issue definitions</b>
section provides an extensive list of web vulnerabilities, complete with
descriptions and references. This resource can be valuable for
referencing vulnerabilities in reports or assisting in describing a
particular vulnerability that may have been identified during manual
testing.</p></li><li><p><strong>Scope settings</strong>: This setting allows us to control the target scope in
Burp Suite. It enables us to include or exclude specific domains/IPs to
define the scope of our testing. By managing the scope, we can focus on
the web applications we are specifically targeting and avoid capturing
unnecessary traffic.</p></li></ol><p>Overall, the <b>Target</b> tab offers features beyond scoping, allowing us
to map out web applications, fine-tune our target scope, and access a
comprehensive list of web vulnerabilities for reference purposes.</p><h4>Challenge</h4><p>Take a look around the site on <code>http://MACHINE_IP/</code> — we will be using this a lot throughout the module. Visit every other page that is linked on the homepage, then check your sitemap — one endpoint should stand out as being very unusual! </p><p>Visit this in your browser (or use the "Response" section of the site map entry for that endpoint)</p></div>

## The Burp Suite Browser

<div><p>If the previous tasks seemed overly complex, rest assured, this topic
will be a lot simpler.</p><p>In addition to modifying our regular web browser to work with the
proxy, Burp Suite also includes a built-in Chromium browser that is
pre-configured to use the proxy without any of the modifications we just
had to do.</p><p>To start the Burp Browser, click the <code>Open Browser</code> button
in the proxy tab. A Chromium window will pop up, and any requests made
in this browser will go through the proxy.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/61ee07fd18e8bac9ec6a566c25a3e814.png"/></p><p><strong>Note:</strong> There are many settings related to the Burp Browser in the project options and user options settings. Make sure to
explore and customise them as needed.</p><p>However, if you are running Burp Suite on Linux as the root user (as
is the case with the AttackBox), you may encounter an error preventing
the Burp Browser from starting due to the inability to create a sandbox
environment.</p><p>There are two simple solutions to this:</p><ol><li><strong>Smart option:</strong> Create a new user and run Burp Suite
under a low-privilege account to allow the Burp Browser to run without
issues.</li><li><strong>Easy option:</strong> Go to
<code>Settings -&gt; Tools -&gt; Burp's browser</code> and check
the <code>Allow Burp's browser to run without a sandbox</code>
option. Enabling this option will allow the browser to start without a
sandbox. However, please be aware that this option is disabled by
default for security reasons. If you choose to enable it, exercise
caution, as compromising the browser could grant an attacker access to
your entire machine. In the training environment of the AttackBox, this
is unlikely to be a significant issue, but use it responsibly.</li></ol></div>

## Scoping and Targeting

<div><p>Finally, we come to one of the most important aspects of using the
Burp Proxy: <strong>Scoping</strong>.</p><p>Capturing and logging all of the traffic can quickly become
overwhelming and inconvenient, especially when we only want to focus on
specific web applications. This is where scoping comes in.</p><p>By setting a scope for the project, we can define what gets proxied
and logged in Burp Suite. We can restrict Burp Suite to target only the
specific web application(s) we want to test. The easiest way to do this
is by switching to the <code>Target</code> tab, right-clicking on our
target from the list on the left, and selecting
<code>Add To Scope</code>. Burp will then prompt us to choose whether we
want to stop logging anything that is not in scope, and in most cases,
we want to select <code>yes</code>.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/645b19f5d5848d004ab9c9e2/room-content/5db0a2b0597830ae32aaaf9b80d73187.gif"/><br/></p><p>To check our scope, we can switch to the <strong>Scope settings</strong>
sub-tab within the <strong>Target</strong> tab.</p><p>The Scope settings window allows us to control our target scope by
including or excluding domains/IPs. This section is powerful and worth
spending time getting familiar with.</p><p>However, even if we disabled logging for out-of-scope traffic, the
proxy will still intercept everything. To prevent this, we need to go to
the <b>Proxy settings</b> sub-tab and select <code>And</code><code>URL</code><code>Is in target scope</code> from the "Intercept Client Requests"
section.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/645b19f5d5848d004ab9c9e2/room-content/97db105960dfe71e42855461e3ef0de2.png"/><br/></p><p>Enabling this option ensures that the proxy completely ignores any
traffic that is not within the defined scope, resulting in a cleaner
traffic view in Burp Suite.</p></div>

## Proxying HTTPS

<div><p><strong>Note:</strong> The AttackBox is already configured to solve
the problem posed in this task. If you use the AttackBox and don't
wish to read through the information here, you can skip to the next
task.</p><p>When intercepting HTTP traffic, we may encounter an issue when
navigating to sites with TLS enabled. For example, when accessing a site
like <code>https://google.com/</code>, we may receive an error
indicating that the PortSwigger Certificate Authority (CA) is not
authorised to secure the connection. This happens because the browser
does not trust the certificate presented by Burp Suite.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/8b4b43cac91cd9a80622b953598d05eb.png"/></p><p>To overcome this issue, we can manually add the PortSwigger CA
certificate to our browser's list of trusted certificate authorities.
Here's how to do it:</p><ol><li><p><strong>Download the CA Certificate:</strong> With the Burp Proxy
activated, navigate to http://burp/cert. This will download a file
called <code>cacert.der</code>. Save this file somewhere on your
machine.</p></li><li><p><strong>Access Firefox Certificate Settings:</strong> Type
<code>about:preferences</code> into your Firefox URL bar and press
<b>Enter</b>. This will take you to the Firefox settings page. Search the page
for "certificates" and click on the <b>View Certificates</b> button.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/a9de0495b2ac6738520c8f9946afdecb.png"/></p></li><li><p><strong>Import the CA Certificate:</strong> In the Certificate
Manager window, click on the <b>Import</b> button. Select the
<code>cacert.der</code> file that you downloaded in the previous
step.</p></li><li><p><strong>Set Trust for the CA Certificate:</strong> In the subsequent window that appears, check the box that says "Trust this CA to identify websites" and click
OK.</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/23e5cb317d00c1a5e64def1d46fa9301.png"/></p></li></ol><p>By completing these steps, we have added the PortSwigger CA
certificate to our list of trusted certificate authorities. Now, we
should be able to visit any TLS-enabled site without encountering the
certificate error.</p><p>You can watch the following video for a visual demonstration of the
full certificate import process:</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/fb2a8717ae887eda024a7791d83cefaf.gif"/></p><p>By following these instructions, you can ensure that your browser
trusts the PortSwigger CA certificate and securely communicates with
TLS-enabled websites through the Burp Suite Proxy.</p></div>

## Example Attack

<div><p>Having looked at how to set up and configure our proxy, let's go
through a simplified real-world example.</p><p>We will start by taking a look at the support form at
<code>http://MACHINE_IP/ticket/</code>:</p><p><img src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/5b50c536c72d943a3aa5665bcf8858a5.png"/></p><p>In a real-world web app pentest, we would test this for a variety of
things, one of which would be Cross-Site Scripting (or XSS). If you have
not yet encountered XSS, it can be thought of as injecting a client-side
script (usually in Javascript) into a webpage in such a way that it
executes. There are various kinds of XSS – the type that we are using
here is referred to as "Reflected" XSS, as it only affects the person
making the web request.</p><h4>Walkthrough</h4><p>Try typing: <code>&lt;script&gt;alert("Succ3ssful XSS")&lt;/script&gt;</code>, into the "Contact Email" field. You should find that there is a client-side filter in place which prevents you from adding any special characters that aren't allowed in email addresses:</p><p><br/></p><p><img alt="GIF demonstrating the client-side filter" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/04acd78be44400cf105c7d41b104b7fe.gif"/></p><p>Fortunately for us, client-side filters are absurdly easy to bypass. 
There are a variety of ways we could disable the script or just prevent
 it from loading in the first place.</p><p>Let's focus on simply bypassing the filter for now.</p><p>First, make sure that your Burp Proxy is active and that intercept is on.</p><p>Now, enter some legitimate data into the support form. For example: 
"pentester@example.local" as an email address, and "Test Attack" as a 
query.</p><p>Submit the form <span>—</span> the request should be intercepted by the proxy.</p><p>With the request captured in the proxy, we can now change the email field to be our very simple payload from above: <code>&lt;script&gt;alert("Succ3ssful XSS")&lt;/script&gt;</code>. After pasting in the payload, we need to select it, then URL encode it with the <code>Ctrl + U</code> shortcut to make it safe to send. This process is shown in the GIF below:</p><p><img alt="GIF demonstrating the explained process of intercepting and URL encoding the pasted payload" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/58c5bf5382cdee55ab12e0752d819ebe.gif"/></p><p>Finally, press the "Forward" button to send the request.</p><p>You should find an alert box from the site indicating a successful XSS attack!</p><p><img alt="Screenshot showing the successful XSS attack" src="https://cdn-images.tryhackme.com/user-uploads/5d9e176315f8850e719252ed/room-content/0ee12f5040b4c2898a71c1300a76f03f.png"/></p></div>

## Conclusion

<div><p>Congratulations on completing the Burp Basics room! You now have a
solid understanding of the Burp Suite interface, configuration options,
and the Burp Proxy. These skills will be essential as you continue your
journey in web and mobile application penetration testing.</p><p>To further enhance your skills, I encourage you to practice and
experiment with Burp Suite. Explore its features, try different
configurations, and familiarise yourself with its various tools. The
more you use Burp Suite, the more proficient you will become in
identifying and exploiting vulnerabilities in web applications.</p><p>In the next room of the module, we will dive deeper into <a href="#">Burp Suite
Repeater</a>, another powerful tool for manual testing and manipulation
of web application requests. Stay curious and keep learning!</p><p>Stay curious and keep learning!</p></div>
