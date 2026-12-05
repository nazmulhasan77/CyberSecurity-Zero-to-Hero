# Windows Command Line

## Introduction

<div><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/HiuSUGBZt0Cw4Jt_mCD7kQ/embed"></iframe></p><p>Everyone prefers a graphical user interface (GUI) until they master a command-line interface (CLI). There are many reasons for that. One reason is that GUIs are usually intuitive. If someone offers you a GUI interface you are unfamiliar with, you can quickly poke around and discover a non-trivial part. Compare this with dealing with a CLI, i.e., a prompt.</p><p>CLI interfaces usually have a learning curve; however, as you master the command line, you will find it faster and more efficient. Consider this trivial example: How many clicks do you need to find your IP address using the graphical desktop? Using the command-line interface, you don’t even need to raise your hands off the keyboard. Let’s say you want to recheck your IP address. You need to issue the same command instead of moving the mouse pointer to every corner of your screen.</p><p>There are many other advantages to using a CLI besides speed and efficiency. We will mention a few:</p><ul><li><strong>Lower resource usage</strong>: CLIs require fewer system resources than graphics-intensive GUIs. In other words, you can run your CLI system on older hardware or systems with limited memory. If you are using cloud computing, your system will require lower resources, which in turn will lower your bill.</li><li><strong>Automation</strong>: While you can automate GUI tasks, creating a batch file or script with the commands you need to repeat is much easier.</li><li><strong>Remote management</strong>: CLI makes it very convenient to use SSH to manage a remote system such as a server, router, or an IoT device. This approach works well on slow network speeds and systems with limited resources.</li></ul><h2><span>Learning Objectives</span></h2><p>The purpose of this room is to teach you how to use MS Windows Command Prompt <code>cmd.exe</code>, the default command-line interpreter in the Windows environment. We will learn how to use the command line to:</p><ul><li>Display basic system information</li><li>Check and troubleshoot network configuration</li><li>Manage files and folders</li><li>Check running processes</li></ul><h2><span>Room Prerequisites</span></h2><p>Before starting this room, you should have finished the <a href="#">Windows and AD Fundamentals</a> module.</p><p>Press the <strong>Start Lab Machine</strong> button below.

</p>

Start the AttackBox by pressing the <strong>Start AttackBox</strong> button at the top of this page. The AttackBox machine will start in Split-Screen view. If it is not visible, use the blue <strong>Show Split View</strong> button at the top of the page.<p></p><p>You can use the SSH client on the AttackBox to connect to <code>MACHINE_IP</code> with the following credentials:</p><ul><li>Username: <code>user</code></li><li>Password: <code>CyberLab123!</code></li></ul><h4>Establishing an SSH Connection from the AttackBox</h4><p>If this is the first time you initiate an SSH connection from the AttackBox to a target system, the steps are shown in the screenshot below, and they are the following:</p><ol><li>Start the AttackBox’s terminal by clicking the terminal icon marked with 1.</li><li>To connect to the target VM, issue the command <code>ssh user@MACHINE_IP</code> as <code>user</code> is the username in this case.</li><li>Because this is your first time connecting to this target VM, you will be asked to trust this connection. Answer with <strong>yes</strong> as marked with 3.</li><li>Enter your password <code>CyberLab123!</code>. Please note that the password will not appear as you type it.</li></ol><p align="center"><img alt="Starting the terminal on the AttackBox and connecting the target VM using SSH." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1724312337656.png"/></p></div>

## Basic System Information

<div><p align="center"><img alt="MS Windows computer screen saying Hi to the user." src="https://cdn-images.tryhackme.com/user-uploads/5f04259cf9bf5b57aed2c476/room-content/5f04259cf9bf5b57aed2c476-1718097946516"/></p><p>Before issuing commands, we should note that we can only issue the commands within the Windows Path. You can issue the command <code>set</code> to check your path from the command line. The terminal output below shows the path where MS Windows will execute commands, as indicated by the line starting with <code>Path=</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;set
ALLUSERSPROFILE=C:\ProgramData
[...]
LOGNAME=strategos
NUMBER_OF_PROCESSORS=2
OS=Windows_NT
Path=C:\Windows\system32;C:\Windows;C:\Windows\System32\Wbem;C:\Windows\System32\WindowsPowerShell\v1.0\;C:\Windows\System32\OpenSSH\;C:\Windows\system32\config\systemprofile\AppData\Local\Microsoft\WindowsApps;C:\Users\strategos\AppData\Local\Microsoft\WindowsApps;
[...]</span></code></pre></div></div><p>Let’s use the <code>ver</code> command to determine the operating system (OS) version. The terminal below shows an example output.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;ver                                                                                                                                              
Microsoft Windows [Version 10.0.17763.1821]</span></code></pre></div></div><p>Enough warming up. Let’s discover more in-depth information about the system. We can run the <code>systeminfo</code> command to list various information about the system such as OS information, system details, processor and memory. The terminal below shows a snippet of the displayed output.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;systeminfo

Host Name:                 WIN-SRV-2019
OS Name:                   Microsoft Windows Server 2019 Datacenter
OS Version:                10.0.17763 N/A Build 17763
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Server
OS Build Type:             Multiprocessor Free
[...]</span></code></pre></div></div><p>Before moving on, it is good to mention a couple of tricks.</p><p>First, you can pipe it through <code>more</code> if the output is too long. Then, you can view it page after page by pressing the space bar button. To demonstrate this, try running <code>driverquery</code> and compare it with running <code>driverquery | more</code>. In the latter, you can display the output page by page and you can exit it using <code>CTRL + C</code>.</p><ul><li><code>help</code> - Provides help information for a specific command</li><li><code>cls</code> - Clears the Command Prompt screen.</li></ul></div>

## Network Troubleshooting

<div><p>Most of us are used to looking up MS Windows network configuration from the GUI interface. The command-line interface provides many networking-related commands to look up your current configuration, check ongoing connections, and troubleshoot networking issues.</p><h2><span>Network Configuration</span></h2><p>You can check your network information using <code>ipconfig</code>. The terminal output below shows our IP address, subnet mask, and default gateway.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;ipconfig

Windows IP Configuration

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . : eu-west-1.compute.internal
   Link-local IPv6 Address . . . . . : fe80::90df:4861:ba40:f2a8%4
   IPv4 Address. . . . . . . . . . . : 10.10.230.237
   Subnet Mask . . . . . . . . . . . : 255.255.0.0
   Default Gateway . . . . . . . . . : 10.10.0.1</span></code></pre></div></div><p>You can also use <code>ipconfig /all</code> for more information about your network configuration. As shown in the terminal below, we can view our DNS servers and confirm that DHCP is enabled.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
   NetBIOS over Tcpip. . . . . . . . : Enabled</span></code></pre></div></div><h2><span>Network Troubleshooting</span></h2><p>One common troubleshooting task is checking if the server can access a particular server on the Internet. The command syntax is <code>ping target_name</code>. Inspired by ping-pong, we send a specific ICMP packet and listen for a response. If a response is received, we know that we can reach the target and that the target can reach us.</p><p>Let’s find out if we reach <code>example.com</code>. In the terminal output below, we can see that we have successfully received four replies. Furthermore, we got some statistics; for instance, the average round trip time is 78 milliseconds.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
    Minimum = 78ms, Maximum = 78ms, Average = 78ms</span></code></pre></div></div><p>Another valuable tool for troubleshooting is <code>tracert</code>, which stands for <em>trace route</em>. The command <code>tracert target_name</code> traces the network route traversed to reach the target. Without getting into more details, it expects the routers on the path to notify us if they drop a packet because its time-to-live (TTL) has reached zero. The terminal output below shows that we passed through 15 routers before reaching our target.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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

Trace complete.</span></code></pre></div></div><h2><span>More Networking Commands</span></h2><p>One networking command worth knowing is <code>nslookup</code>. It looks up a host or domain and returns its IP address. The syntax <code>nslookup example.com</code> will look up <code>example.com</code> using the default name server; however, <code>nslookup example.com 1.1.1.1</code> will use the name server <code>one.one.one.one</code>. The terminal below shows the output of both commands. The results are identical; however, you can see that the answers were retrieved from different name servers.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
          93.184.215.14</span></code></pre></div></div><p>The final networking command we will cover in this room is <code>netstat</code>. This command displays current network connections and listening ports. A basic <code>netstat</code> command with no arguments will show you established connections, as shown below. In this case, we only have one SSH connection; we figured out it is SSH because it is bound to port 22.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;netstat

Active Connections

  Proto  Local Address          Foreign Address        State
  TCP    10.10.230.237:22       ip-10-11-81-126:53486  ESTABLISHED</span></code></pre></div></div><p>If you are curious about the other options, run <code>netstat /?</code> to display the help page. We opted for the following options:</p><ul><li><code>-a</code> displays all established connections and listening ports</li><li><code>-b</code> shows the program associated with each listening port and established connection</li><li><code>-o</code> reveals the process ID (PID) associated with the connection</li><li><code>-n</code> uses a numerical form for addresses and port numbers</li></ul><p>We combine these four options and execute the <code>netstat -abon</code> command. The result is quite long, but we display the first few lines in the terminal below. It is clear now that the executable <code>sshd.exe</code> is responsible for listening for incoming connections on port 22, as shown in the first line. We can also see the process ID (PID) associated with each connection.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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

## File and Disk Management

<div><p>You have learned to look up basic system information and check the network configuration. Now, let’s discover how to browse the directories and move files around.</p><h2><span>Working With Directories</span></h2><p>You can use <code>cd</code> without parameters to display the current drive and directory. It is the equivalent of asking the system, <em>where am I?</em></p><p>You can view the child directories using <code>dir</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
              11 Dir(s)  14,984,953,856 bytes free</span></code></pre></div></div><p>Note that you can use the following options with <code>dir</code>:</p><ul><li><code>dir /a</code> - Displays hidden and system files as well.</li><li><code>dir /s</code> - Displays files in the current directory and all subdirectories.</li></ul><p>You can type <code>tree</code> to visually represent the child directories and subdirectories.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
└───Videos</span></code></pre></div></div><p>You can change to any directory by using the command <code>cd target_directory</code>; this is equivalent to double-clicking the <code>target_directory</code> on your desktop. Furthermore, you can use <code>cd ..</code> to go up one level. An example is shown in the terminal output below.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;cd
C:\

C:\&gt;cd Users

C:\Users&gt;cd 
C:\Users 

C:\Users&gt;cd .. 

C:\&gt;cd 
C:\ </span></code></pre></div></div><p>To create a directory, use <code>mkdir directory_name</code>; <code>mkdir</code> stands for <em>make directory</em>. To delete a directory, use <code>rmdir directory_name</code>; <code>rmdir</code> stands for <em>remove directory</em>. The terminal output below shows creating and deleting a directory.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
               2 Dir(s)  14,984,724,480 bytes free</span></code></pre></div></div><h2><span>Working With Files</span></h2><p>You are working with the command line. You are curious about the contents of a particular text file. You can easily view text files with the command <code>type</code>. This command will dump the contents of the text file on the screen; this is convenient for files that fit within your terminal window. You might want to consider <code>more</code> for longer text files. This command will display enough text file contents to fill your terminal window. In other words, for long text files, <code>more</code> will display a single page and wait for you to press <code>Spacebar</code> to move by one page (flip the page) or <code>Enter</code> to move by one line.</p><p>The <code>copy</code> command allows you to copy files from one location to another. The following terminal output provides an example.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
               2 Dir(s)  14,983,409,664 bytes free</span></code></pre></div></div><p>Similarly, you can move files using the <code>move</code> command. An example is shown in the terminal output below.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
               2 Dir(s)  14,983,409,664 bytes free</span></code></pre></div></div><p>Finally, we can delete a file using <code>del</code> or <code>erase</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
               2 Dir(s)  14,983,409,664 bytes free</span></code></pre></div></div><p>We can use the wildcard character <code>*</code> to refer to multiple files. For example, <code>copy *.md C:\Markdown</code> will copy all files with the extension <code>md</code> to the directory <code>C:\Markdown</code>.</p><p>Time to put these commands to work. The question below asks you to find a file called Hunt inside a folder called Treasure at the top of the C drive. Start at the root with <code>cd \</code> and use <code>dir</code> to look around. When you find the folder, move into it with <code>cd</code> and use <code>type</code> to read the file. If a command seems stuck, press Ctrl+C and try again.</p></div>

## Task and Process Management

<div><p>You must be familiar with MS Windows Task Manager and might be familiar with killing non-responsive processes. Let’s discover how to achieve a similar functionality using the command line.</p><p>We can list the running processes using <code>tasklist</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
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
[...]</span></code></pre></div></div><p>Some filtering is helpful because the output is expected to be very long. You can check all available filters by displaying the help page using <code>tasklist /?</code>. Let’s say that we want to search for tasks related to <code>sshd.exe</code>, we can do that with the command <code>tasklist /FI "imagename eq sshd.exe"</code>. Note that <code>/FI</code> is used to set the filter <em>image name equals</em><code>sshd.exe</code>.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token output">C:\&gt;tasklist /FI "imagename eq sshd.exe"

Image Name                     PID Session Name        Session#    Mem Usage
========================= ======== ================ =========== ============
sshd.exe                      2116 Services                   0      6,992 K
sshd.exe                      2712 Services                   0      7,668 K
sshd.exe                      4752 Services                   0      7,372 K</span></code></pre></div></div><p>With the process ID (PID) known, we can terminate any task using <code>taskkill /PID target_pid</code>. For example, if we want to kill the process with PID <code>4567</code>, we would issue the command <code>taskkill /PID 4567</code>.</p></div>

## Conclusion

<div><p>In this room, we focused on the most practical commands for accessing a networked system over the command line.</p><p>We intentionally omitted a few common commands as we didn’t see a real value for including them in a beginner room. We mention them below so that you know that the command line can be used for other tasks.</p><ul><li><code>chkdsk</code>: checks the file system and disk volumes for errors and bad sectors.</li><li><code>driverquery</code>: displays a list of installed device drivers.</li><li><code>sfc /scannow</code>: scans system files for corruption and repairs them if possible.</li></ul><p>It is important to remember all the commands covered in the previous tasks; moreover, it is equally important to know that <code>/?</code> can be used with most commands to display a help page.</p><p>In this room, we used the command <code>more</code> in two ways:</p><ul><li>Display text files: <code>more file.txt</code></li><li>Pipe long output to view it page by page: <code>some_command | more</code></li></ul><p>Equipped with this knowledge, we now know how to display the help page of a new command and how to display long output one page at a time.</p><p>Here is a cheat sheet of the commands from this room: <code>ver</code> and <code>systeminfo</code> (system details), <code>ipconfig /all</code>, <code>ping</code>, <code>tracert</code>, <code>nslookup</code>, <code>netstat -abon</code> (network), <code>cd</code>, <code>dir</code>, <code>tree</code>, <code>mkdir</code>, <code>rmdir</code>, <code>type</code>, <code>more</code>, <code>copy</code>, <code>move</code>, <code>del</code> (files), <code>tasklist</code> and <code>taskkill</code> (processes), and <code>shutdown /r</code>, <code>/s</code>, <code>/a</code> (power). One more trick: to create a small text file, run <code>echo Hello &gt; hello.txt</code>, then read it back with <code>type hello.txt</code>.</p><p>Now that you know the Windows command line, it is time to move to the <a href="#">Windows PowerShell</a> room.</p></div>
