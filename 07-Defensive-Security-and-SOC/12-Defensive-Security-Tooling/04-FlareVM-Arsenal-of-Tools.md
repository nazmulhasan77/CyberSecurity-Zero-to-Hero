# FlareVM: Arsenal of Tools

## Introduction

<div><p><b>FlareVM</b>, or "<b>Forensics, Logic Analysis, and Reverse Engineering</b>," stands out as a comprehensive and carefully curated collection of specialized tools uniquely designed to meet the specific needs of reverse engineers, malware analysts, incident responders, forensic investigators, and penetration testers. This toolkit, expertly crafted by the FLARE Team at FireEye, is a powerful aid in unravelling digital mysteries, gaining insight into malware behaviour, and delving into the complex details within executables. </p><br/><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/6rM2m-bfkEydmVPsYr9kFA/embed"></iframe></p><h2>Learning Objectives</h2><ul><li>Explore tools inside the FlareVM.</li><li>Learn how to use tools to analyze potentially malicious processes effectively.</li><li><span>Be familiar with the tools used for static analysis of malicious documents and binaries.</span><br/></li></ul><h2>Room Prerequisites</h2><p>This room expects that you are familiar with various technical terms related to Windows and processes. If you are unfamiliar with these 
terms, please consider joining the <a href="#">Pre Security</a> path.</p><h2>VM Access</h2><p>Getting your hands on this tool can be pretty daunting at first, as building it starting from scratch takes a lot of time, and the installation will take several hours! Thankfully, we have already included this machine in this room. </p><p>Click on the <b>Start Lab Machine</b> button below. This should initialize an instance on FlareVM.</p>


We will use the tool inside t<span>he machine attached to this task. </span><span>The machine will start in a split-screen view. If you opt to access the machine via R</span><span>emote Desktop (</span><span class="glossary-term">RDP</span><span>), y</span><span>ou may also use the following credentials below.</span><p></p><p></p><div><img alt="CyberLab credentials." src="https://cdn-images.tryhackme.com/user-uploads/5dbea226085ab6182a2ee0f7/room-content/0cbfa0d0f3a7f16cefa9fddd04b6de8d.png"/><span><div class="table-scroll-wrapper"><table><tbody><tr><td><b>Username </b></td><td>Administrator</td></tr><tr><td><b>Password </b></td><td>letmein123!</td></tr><tr><td><b>IP Address </b></td><td>MACHINE_IP</td></tr></tbody></table></div></span></div><p></p><p></p><p><br/></p><p>Almost all the files we will use in this room are located in the <strong>C:\Users\Administrator\Desktop\Sample</strong> folder.</p><p><b>Disclaimer</b>: The FlareVM machine attached to this room contains malicious sample files as part of the practical exercises and has no internet access. These files should not be downloaded, executed (outside the FlareVM machine), or distributed under any circumstances. Doing so could potentially harm your system or network. Always handle such files only in isolated, controlled, and secure environments.</p></div>

## Arsenal of Tools

<div><p>In this task, we'll introduce you to tools inside the FlareVM. It <span>has many specialized forensics, incident response, and malware investigation tools.</span></p><p>Below are the tools grouped by their category. </p><h2>Reverse Engineering &amp; Debugging</h2><p>Reverse engineering is like solving a puzzle backward: you take a finished product apart to understand how it works. Debugging is identifying errors, understanding why they happen, and correcting the code to prevent them.</p><ul><li><strong>Ghidra</strong> - NSA-developed open-source reverse engineering suite.<br/></li><li><strong>x64dbg</strong> - Open-source debugger for binaries in x64 and x32 formats.<br/></li><li><strong>OllyDbg</strong> - Debugger for reverse engineering at the assembly level.<br/></li><li><strong>Radare2</strong> - A sophisticated open-source platform for reverse engineering.</li><li><strong>Binary Ninja</strong> - A tool for disassembling and decompiling binaries.<br/></li><li><strong>PEiD</strong> - Packer, cryptor, and compiler detection tool.</li></ul><h2>Disassemblers &amp; Decompilers</h2><p>Disassemblers and Decompilers are crucial tools in malware analysis. They help analysts understand malicious software’s behaviour, logic, and control flow by breaking it into a more understandable format. The tools mentioned below are commonly used in this category.</p><ul><li><strong>CFF Explorer</strong> - A PE editor designed to analyze and edit Portable Executable (PE) files.</li><li><strong>Hopper Disassembler</strong> - A Debugger, disassembler, and decompiler.</li><li><strong>RetDec</strong> - Open-source decompiler for machine code.</li></ul><h2>Static &amp; Dynamic Analysis</h2><p>Static and dynamic analysis are two crucial methods in cyber security for examining malware. Static analysis involves inspecting the code without executing it, while dynamic analysis involves observing its behaviour as it runs. The tools mentioned below are commonly used in this category.</p><ul><li><strong>Process Hacker</strong> - Sophisticated memory editor and process watcher.</li><li><strong>PEview</strong> - A portable executable (PE) file viewer for analysis.</li><li><strong>Dependency Walker</strong> - A tool for displaying an executable’s DLL dependencies.</li><li><strong>DIE (Detect It Easy)</strong> - A packer, compiler, and cryptor detection tool.</li></ul><h2>Forensics &amp; Incident Response</h2><p>Digital Forensics involves the collection, analysis, and preservation of digital evidence from various sources like computers, networks, and storage devices. At the same time, Incident Response focuses on the detection, containment, eradication, and recovery from cyberattacks. The tools mentioned below are commonly used in this category.</p><ul><li><strong>Volatility</strong> - RAM dump analysis framework for memory forensics.</li><li><strong>Rekall</strong> - Framework for memory forensics in incident response.</li><li><strong>FTK Imager</strong> - Disc image acquisition and analysis tools for forensic use.</li></ul><h2>Network Analysis</h2><p> Network Analysis includes different methods and techniques for studying and analysing networks to uncover patterns, optimize performance, and understand the underlying structure and behaviour of the network.</p><ul><li><strong>Wireshark</strong> - Network protocol analyzer for traffic recording and examination.<br/></li><li><strong>Nmap</strong> - A vulnerability detection and network mapping tool.<br/></li><li><strong>Netcat</strong> - Read and write data across network connections with this helpful tool.</li></ul><h2>File Analysis</h2><p>File Analysis is a technique used to examine files for potential security threats and ensure proper file permissions.</p><ul><li><strong>FileInsight</strong> - A program for looking through and editing binary files.</li><li><strong>Hex Fiend</strong> - Hex editor that is light and quick.</li><li><strong>HxD</strong> - Binary file viewing and editing with a hex editor.</li></ul><h2>Scripting &amp; Automation</h2><p>Scripting and Automation involve using scripts such as PowerShell and Python to automate repetitive tasks and processes, making them more efficient and less prone to human error.</p><ul><li><strong>Python</strong> - Mainly automation-focused on Python modules and tools.</li><li><strong>PowerShell Empire</strong> - Framework for PowerShell post-exploitation.</li></ul><h2>Sysinternals Suite</h2><p>The Sysinternals Suite is a collection of advanced system utilities designed to help IT professionals and developers manage, troubleshoot, and diagnose Windows systems.</p><ul><li><strong>Autoruns</strong> - Shows what executables are configured to run during system boot-up.</li><li><strong>Process Explorer</strong> - Provides  information about running processes.</li><li><strong>Process Monitor</strong> -Monitors and logs real-time process/thread activity.</li></ul><br/><p>Have you checked all the categories? There are a lot, right? Worry not, as we won't tackle all those tools right now—it could take months to finish! We want to present you with the concept of having a single box filled with tools for different purposes, giving you an idea of what could work best for the specific task.</p><p>In the next task, we will discuss the standard tools used for investigation</p></div>

## Commonly Used Tools for Investigation: Overview

<div><p>Let's examine the tools we will focus on in this room. These tools are the basic ones used for initial investigations. See the list below.</p><div class="table-scroll-wrapper"><table class="table table-bordered"><thead><tr><td><strong>Tool</strong></td><td><strong>Investigative Value</strong></td></tr></thead><tbody><tr><td>Procmon</td><td>A helpful tool for tracking system activity, especially regarding malware research, troubleshooting, and forensic investigations.</td></tr><tr><td>Process Explorer</td><td>Allows you to see the Process of the Parent-child relationship, DLLs loaded, and its path.</td></tr><tr><td>HxD</td><td>Malicious files can be examined or altered via hex editing.</td></tr><tr><td>Wireshark</td><td>Observing and investigating network traffic to look for unusual activity.</td></tr><tr><td>CFF Explorer</td><td>Can generate file hashes for integrity verification, authenticate the source of system files, and validate their validity.</td></tr><tr><td>PEStudio</td><td>Static analysis or studying executable file properties without running the files.</td></tr><tr><td>FLOSS</td><td>Extracts and de-obfuscates all strings from malware programs using advanced static analysis techniques. </td></tr></tbody></table></div><br/><p> You can follow along and open the tools and files on the FlareVM while we discuss the overview of some of these tools.</p><br/><h2>Process Monitor (Procmon)</h2><p>A powerful Windows tool designed to help you record issues with your system's apps. It lets you <strong>see, record, and keep track of system and Windows file activity in real-time</strong>. Process Monitor is helpful for <strong>tracking system activity, especially regarding malware research, troubleshooting, and forensic investigations</strong>. It keeps real-time tabs on the file system, registry, and thread/process activity.</p><p>Here's how to utilize it effectively for investigation.</p><p><img alt="the image shows how to leverage the tool. Here, we filtered for the process lsass.exe to see information about it." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727302306550.png"/></p><p>According to this log entry, the Local Security Authority Subsystem Service (LSASS)- related process lsass.exe has successfully read a file. LSASS handles authentication and frequently communicates with crucial system files such as lsasrv.dll (Local Security Authority Server Service).</p><p>Although this is a standard system process, LSASS may be the target of credential dumping attacks if you are examining logs for indications of malicious activity. Mimikatz and other tools frequently try to access LSASS memory. In these situations, you should watch for any additional suspicious activity related to LSASS, such as odd access patterns or processes reading or writing to lsass.exe.</p><p>Don’t worry—the sample above does not show any malware signs!</p><br/><h2>Process Explorer (Procexp)</h2><p>Process Explorer offers in-depth insights into the active processes running on your computer. It allows you to delve into the inner workings of your system, providing a comprehensive list of currently running processes and their linked user accounts. If you've ever been curious about which program is accessing a specific file or folder, Process Explorer can provide us with that information.</p><p><img alt="The image shows the process and it's parent. We can validate the process ID and other information of the process here" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727171765939.png"/></p><p>As you can see from the image above, the CFF Explorer app is open. Using <b>Process Explorer(procexp), </b>located on the desktop, we identified the process and its parent process. This is usually pretty useful when we want to monitor what other processes are being spawned, such as from a Word document, an LNK file, or even an ISO file, as threat actors typically abuse these.</p><br/><h2>HxD</h2><p>HxD is a quick and flexible hex editor for editing files, memory, and drives of any capacity. It can be applied to forensic investigation, data recovery, debugging, and exact manipulation of binary data. Important features include viewing file and memory contents, editing, searching, and comparing hex data. Let's look at how the tool works.</p><p><img alt="The image shows the hex value of a file" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785692.png"/></p>

This HxD hex editor snapshot shows the binary file <b>possible_medusa.txt</b>. The hex data on the left indicates the file's contents in hexadecimal, and the ASCII interpretation appears on the right. Interestingly, the file starts with<b> 4D 5A (Little Endian)</b>, indicating it is executable.<p></p><p>The <b>Data Inspector</b> on the right allows you to examine individual bytes by displaying their values in many data types (e.g., integer, float), facilitating a more straightforward data evaluation.</p><p>By permitting in-depth examination of a file's unprocessed hexadecimal data, HxD facilitates inquiry by identifying file kinds, structures, and possible corruption. Its Data Inspector feature helps by offering insights into particular byte values.</p><br/><h2>CFF Explorer</h2><p>With the help of CFF Explorer's comprehensive file information, investigators can generate file hashes for integrity verification, authenticate the source of system files, and validate their validity (e.g., by looking for unusual alterations). This is important to know when analyzing malware since dangerous code may be hidden in altered system files.</p><p><img alt="the image shows the information of the file when opened using the CFF explorer tool." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785706.png"/></p><p>The <b>cryptominer.bin</b> file's details are displayed in the sample. On September 23, 2024, a 64-bit
Portable Executable file was generated. The file's information can be verified by its hashes (SHA-1 and MD5). During investigations, this tool aids in confirming file information lookup and locating possible problems.</p><br/><h2>Wireshark</h2><p>Regarding network traffic analysis, Wireshark is a powerful tool that investigators may use to hunt down dubious connections, examine protocols, and spot possible assaults or data exfiltration. In this case, TLSv1.2 suggests a secure, encrypted connection that can mask harmful activity or safeguard legitimate traffic.</p><p><img alt="the image shows the capabilities of wireshark such as capturing the network traffic. We can see here the source and destination IP and also the port and protocol used." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785704.png"/></p><p>This Shows captured packets with details about the protocol, source, destination, and other information. Most packets show that TLSv1.2 and TCP are being used for encrypted transmission. The raw packet data is shown in ASCII and hexadecimal forms, with a significant chunk encrypted using TLSv1.2.</p><p>You can check our Wireshark module <a href="#">here</a> if you would like to dig deeper into this tool.</p><br/><h2>PEStudio</h2><p>Static analysis, or studying executable file properties without running the files, is done with PEstudio. This feature is beneficial in several situations. PEstudio offers a variety of information about a file without putting users in danger of execution, which aids in identifying executables that seem suspect or harmful.</p><p>So, how does it work? Let's look at the image below.</p><p><img alt="this image shows information about the certain file that you wish to examine." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170785666.png"/></p><p>This example shows the examination of an executable file, PSexec.exe ( <b>not in the VM; this is a pure example only</b>), using PEstudio 9.22, a static malware analysis tool. The file has a dual purpose—legitimate for system administrators but potentially exploited by hackers for remote access.</p><p>The file's <b>entropy value of 6.596</b> indicates a remote chance of packing or encryption, which is typical of dangerous software. <b>Version 2.34</b> of this 32-bit console-based application allows it to run programs remotely, a feature frequently used to migrate laterally during attacks. The file is assembled using <b>Visual C++ 8</b>.</p><p>The dual-use nature of <strong>PsExec<strong>, typically legitimate but suspicious in compromised environments, combined with <strong>low to medium indicators</strong> and moderately high entropy, makes its presence on a system concerning, especially if remote code execution is not expected. Its use in <strong>post-exploitation phases</strong> warrants further investigation to determine if it’s being misused maliciously.</strong></strong></p><br/><h2>FLOSS</h2><p>Using advanced static analysis techniques, the FLARE Obfuscated String Solver (FLOSS, formerly FireEye Labs Obfuscated String Solver) automatically extracts and de-obfuscates all strings from malware programs. Like strings.exe, it can enhance the basic static analysis of unknown binaries. FLOSS also includes more Python scripts in the script's directory, which can be used to load the script's output into other programs like IDA Pro or Binary Ninja.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-shell"><code class="language-shell">PS C:<span class="token punctuation">\</span>Users<span class="token punctuation">\</span>Administrator<span class="token punctuation">\</span>Desktop<span class="token punctuation">\</span>Sample <span class="token operator">&gt;</span> floss .<span class="token punctuation">\</span>cobaltstrike.exe
INFO: floss: extracting static strings
finding decoding <span class="token keyword">function</span> features: <span class="token number">100</span>%<span class="token operator">|</span>█████████████████████████████████████████████<span class="token operator">|</span><span class="token number">74</span>/74 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">0</span>&lt;</span>00:00, <span class="token number">2370.15</span> functions/s, skipped <span class="token number">0</span> library functions<span class="token punctuation">]</span>
INFO: floss.stackstrings: extracting stackstrings from <span class="token number">50</span> functions
extracting stackstrings: <span class="token number">100</span>%<span class="token operator">|</span>██████████████████████████████████████████████████████████████████████████████████████<span class="token operator">|</span><span class="token number">50</span>/50 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">0</span>&lt;</span>00:00, <span class="token number">128.00</span> functions/s<span class="token punctuation">]</span>
INFO: floss.tightstrings: extracting tightstrings from <span class="token number">4</span> functions<span class="token punctuation">..</span>.
extracting tightstrings from <span class="token keyword">function</span> 0x402e80: <span class="token number">100</span>%<span class="token operator">|</span>██████████████████████████████████████████████████████████████████<span class="token operator">|</span><span class="token number">4</span>/4 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">0</span>&lt;</span>00:00, <span class="token number">31.99</span> functions/s<span class="token punctuation">]</span>
INFO: floss.string_decoder: decoding strings
emulating <span class="token keyword">function</span> 0x402e80 <span class="token punctuation">(</span>call <span class="token number">1</span>/1<span class="token punctuation">)</span>: <span class="token number">100</span>%<span class="token operator">|</span>████████████████████████████████████████████████████████████████████████<span class="token operator">|</span><span class="token number">21</span>/21 <span class="token punctuation">[</span>00:0<span class="token operator"><span class="token file-descriptor important">9</span>&lt;</span>00:00,  <span class="token number">2.21</span> functions/s<span class="token punctuation">]</span>
INFO: floss: finished execution after <span class="token number">265.61</span> seconds
INFO: floss: rendering results </code></pre></div></div><details><summary><b>View Results</b></summary><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">FLARE FLOSS RESULTS <span class="token punctuation">(</span>version v3<span class="token punctuation">.</span>1<span class="token punctuation">.</span>0-0-gdb9af41<span class="token punctuation">)</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span><span class="token punctuation">|</span> file path              <span class="token punctuation">|</span> cobaltstrike<span class="token punctuation">.</span>exe                                                                   <span class="token punctuation">|</span><span class="token punctuation">|</span> identified language    <span class="token punctuation">|</span> unknown                                                                            <span class="token punctuation">|</span><span class="token punctuation">|</span> extracted strings      <span class="token punctuation">|</span><span class="token punctuation">|</span><span class="token punctuation">|</span>  static strings        <span class="token punctuation">|</span> 189 <span class="token punctuation">(</span>2050 characters<span class="token punctuation">)</span><span class="token punctuation">|</span><span class="token punctuation">|</span>   language strings     <span class="token punctuation">|</span>   0 <span class="token punctuation">(</span>   0 characters<span class="token punctuation">)</span><span class="token punctuation">|</span><span class="token punctuation">|</span>  stack strings         <span class="token punctuation">|</span> 0                                                                                  <span class="token punctuation">|</span><span class="token punctuation">|</span>  tight strings         <span class="token punctuation">|</span> 0                                                                                  <span class="token punctuation">|</span><span class="token punctuation">|</span>  decoded strings       <span class="token punctuation">|</span> 0                                                                                  <span class="token punctuation">|</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">--</span><span class="token operator">+</span>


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
 ───────────────────────────</code></pre></div></div></details><p>In the example above, FLOSS
extracted <b>189 static strings</b> from the binary, which may contain hardcoded
information such as file <b>paths</b>, <b>URLs </b>(likely for command-and-control servers),
<b>IP addresses</b>, <b>API calls</b>, <b>error messages</b>, <b>registry, encryption keys</b>, and <b>configuration data</b>. However, no decoded strings were identified, suggesting
that FLOSS did not detect or decode dynamically generated or obfuscated strings
during this analysis. Malware frequently uses obfuscated strings to conceal its
malicious behavior.</p></div>

## Analyzing Malicious Files!

<div><p>In this task, we'll get our hands dirty. Let's dive right in!</p><p> Using the tools from our Flare lab machine, we will analyze different executables, run them, and see what it does on a specific machine!</p><p>A suspicious <b>windows.exe</b> file was downloaded by a user on 09/24/2024 at 3:43 AM. This download was flagged as a potential threat. The monitoring team has sent you an email requesting to perform an analysis of it. They have sent you the file, which is now in the <b>C:\Users\Administrator\Desktop\Sample</b> folder.</p><p><img alt=" this image shows the files that we are going to use in this task" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727170544603.png"/></p><p>Our initial approach for this investigation is to perform static analysis to get initial information from the binary. </p><br/><h2>Analysis using PEStudio</h2><p>Let's start with PEStudio. Open the file with this tool. What information can we use here?</p><img alt="this image shows static information about the windows.exe file when opened using PEStudio." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727174706257.png"/><p>For the computed MD5 <code>9FDD4767DE5AEC8E577C1916ECC3E1D6</code> and SHA-1 <code>A1BC55A7931BFCD24651357829C460FD3DC4828F</code> hashes, comparisons with established databases like <a href="https://www.virustotal.com/gui/">VirusTotal</a> are recommended. If there are no known detections, there's a greater chance that it's a fresh or undiscovered malware campaign.</p><p>Although the file claims to be connected to the Windows Registry Editor (REGEDIT), which you can see based on the <b>description</b>, this is likely an attempt to trick people and evade discovery.</p><p>Legitimate REGEDIT tools are usually found in the <strong>C:\Windows\System32</strong> directory
rather than the user's download location.</p><p>What else?</p><p><img alt="this image shows more result when the file windows.exe was opened using PEStudio.&gt;&lt;/p&gt;

&lt;p&gt;If you look at the &lt;b&gt;version field&lt;/b&gt;, it can be said that the presence of Russian text (" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727175229441.png"/>Редактор реестра" - "Registry Editor", "Операционная система Microsoft® Windows®") in the file’s metadata is suspicious, primarily if the user or the organization does not operate in a Russian-speaking environment. This could potentially have profound implications for our organization.</p><p>The absence of a <b>rich header</b>  indicates that the file is potentially packed or
obfuscated to avoid detection by static analysis tools. This is typical behaviour of sophisticated malware that tries to evade detection by altering critical sections of its PE file.</p><p>The<b> function </b>tabs<b></b>list <b>API calls</b> that the file has imported. This is also known as the IAT (Import Address Table). By clicking on the blacklist tab, PeStudio will sort the API by moving all the blacklisted functions to the top. This is useful because it enables us to understand how malware may behave once it compromises a host. The image below shows what API has been imported.</p><p><img alt=" this image shows the API calls that windows.exe uses" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727178234246.png"/></p><p>Here are the important functions that we noted.</p><p><code>set_UseShellExecute</code>: This function allows the process to use the operating system's shell to execute other processes. This is often seen in malware that spawns additional processes to carry out malicious actions.</p><p><code>CryptoStream, RijndaelManaged, CipherMode, CreateDecryptor</code>: These APIs indicate that the executable uses cryptographic functions, specifically Rijndael (AES encryption). Malware may use cryptography to encrypt communication and files or even implement ransomware functionality.</p><br/><h2>Analysis using FLOSS</h2><p>Open PowerShell and go to the directory where our file is, which is <b>C:\Users\Administrator\Desktop\Sample</b>.
Note that it might take a while before the PowerShell prompt appears. Run the command <code>FLOSS.exe .\windows.exe &gt; windows.txt</code>. This will run the tool <strong>floss.exe</strong> and output it to a file named windows.txt in the same directory.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell"><span class="token function">PS</span> C:\Users\Administrator\Desktop\Sample &gt; FLOSS<span class="token punctuation">.</span>exe <span class="token punctuation">.</span>\windows<span class="token punctuation">.</span>exe &gt; windows<span class="token punctuation">.</span>txt
WARNING: floss: <span class="token punctuation">.</span>NET language-specific string extraction is not supported yet
WARNING: floss: FLOSS does NOT attempt to deobfuscate any strings <span class="token keyword">from</span><span class="token punctuation">.</span>NET binaries
INFO: floss: disabled string deobfuscation
INFO: floss: extracting static strings
INFO: floss: finished execution after 0<span class="token punctuation">.</span>34 seconds
INFO: floss: rendering results</code></pre></div></div><p>Open the file and go to the <b>bottom part of the result.</b></p><p><img alt="this image shows  the result when you run the tool floss.exe and output it on a file." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727179931028.png"/></p><p>Aren't these familiar? These are the functions that we saw earlier using the PEStudio tool!</p><h2>Analyze with Process Explorer and Process Monitor</h2><p>In this example, we will analyze the network connectivity of the file <b>cobaltstrike.exe </b>located in <code>C:\Users\Administrator\Desktop\Sample</code>.</p><p>We will try to figure out if the file is making any network connectivity to any possible c2 server.  Let's get started! Run the file <b>cobaltstrike.exe</b> and open <b>Process Explorer</b> on the desktop or from the taskbar. You can also search for it in the Windows search bar. If you manually click the binary <b>Explorer.exe</b> would be the parent process, and cobaltstrike.exe would be the child process. Let's see if that is indeed the case.</p><img alt="this image shows the processes related to cobaltstrike.exe" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727191613610.png"/><p>It is, as you can see from the screenshot above! Remember, this information is crucial, but let's focus on our goal to determine whether this process is making any network connectivity and to what destination. The <b>process ID is 4756</b>. Note that the Process ID might be different from your machine. Right-click on the process, select <b>Properties</b> and go to the <b>TCP/IP</b> tab. We should be able to determine the destination it connects to and the state it sends. </p><img alt="This image actually has a lot of information about the cobaltstrike.exe. We can see the properties of the file here. We focused on the TCP/IP tab as this contains information about network connectivity." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727191613592.png"/><p>There we have it! On another note, when we are doing analysis, it needs to be verified and precise. Therefore, we won't be relying on a single tool. We will use another tool to determine if the information is correct. Stop the process and rerun it. This time, we will use <b>Procmon</b> or <b>Proces Monitor</b>. This is also located on the desktop or in the taskbar.</p><p>When we open Procmon, looking for the binary is challenging as it will list all active processes. What we are going to do is filter it. The image below points to the filter icon. Or you can press <b>CRTL + L</b>.</p><p><img alt="this image shows how to use the filter for process monitor tool" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727192184037.png"/><br/></p><ul><li>Now, using this filter involves several steps. This includes:
<ol><li>Select the <b>Process Name
</b></li><li>Select <b>contains</b></li><li>type any value containing any word related to the process. In this case, <b>cobalt</b></li><li>Click <b>include</b></li><li>And then <b>Add </b>and Click on Apply</li><li>You should be able to see the conditions added.</li></ol></li></ul><p><img alt="This image shows the steps you will use to filter the results of process monitor tool." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727193011175.png"/></p><p>This should give us a more detailed result.</p><p><img alt="this image shows a filtered result concerning the cobaltstrike.exe binary." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727193407393.png"/></p><br/><p>This confirms that the binary was indeed making a connection  to an unknown IP address which is 47.120.46.210.</p></div>

## Conclusion

<div>In this room, we introduced the <strong>FlareVM</strong>, or "<strong>Forensics, Logic Analysis, and Reverse Engineering</strong>", a complete and customized environment designed for incident response, malware reverse engineering, and forensic analysis. We reviewed the installed tools and categorized them based on their purpose. We then discussed some standard tools widely used during an investigation, such as PEStudio, CFF Explorer, Process Monitor, and Process Explorer. Lastly, we acquired hands-on experience in analyzing malicious programs or files using these tools.</div>
