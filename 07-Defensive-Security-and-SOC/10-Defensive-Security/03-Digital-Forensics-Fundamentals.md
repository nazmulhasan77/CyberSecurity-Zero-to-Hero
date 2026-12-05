# Digital Forensics Fundamentals

## Introduction to Digital Forensics

<div><p>Forensics is the application of methods and procedures to investigate and solve crimes. The branch of forensics
that investigates cyber crimes is known as <strong>digital
forensics</strong>. <strong>Cyber crime</strong> is any criminal activity
conducted on or using a digital device. Several tools and techniques are
used to investigate digital devices thoroughly after any crime to find
and analyze evidence for necessary legal action.</p><p><iframe allow="autoplay" allowfullscreen="" src="https://rive.app/s/d8nlLC5Ci0qjOMO3spUzKg/embed"></iframe></p><p>Digital devices have solved many of our problems. Communication all
around the globe is just a matter of a text or call. Due to the vast
usage of digital devices, besides making life easier, an increase in
digital crimes - cyber crimes has also been observed. A variety of
crimes are committed using digital devices.</p><p>Consider an example where law enforcement agencies raid a bank
robber’s place with proper search warrants. Some digital devices,
including a laptop, mobile phone, hard drive, and a USB, were found in
the robber’s home. The law enforcement agency handed over the case to
the digital forensics team. The team collected evidence securely and
conducted a thorough investigation inside their digital forensics lab
equipped with forensics tools. The following evidence was found on
the digital devices:</p><ul><li>A digital map of the bank was found on the suspect’s laptop, which
they kept for planning the robbery.</li><li>A document with the bank’s entrance and escape routes was found on
the suspect’s hard drive.</li><li>A document on the hard drive that listed all the bank’s physical security
controls. The suspect devised plans to bypass the security
measures.</li><li>Some media files, including photos and videos of the suspect’s
previous robberies, were inside the suspect’s laptop.</li><li>After conducting a thorough investigation of the suspect’s mobile
phone, some illegal chat groups and call records related to the bank
robbery were also found.</li></ul><p><img alt="A map of the bank" src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1719849822553.png"/><br/></p><p>All this evidence helped law enforcement in the legal proceedings of
the case. This scenario discusses a case from the start till the end.
Some procedures are followed by the digital forensics team while
collecting the evidence, storing it, analyzing it, and reporting it.
This room will focus on covering the understanding of these procedures.
The following are the learning objectives of this room:</p><h3>Learning Objectives</h3><ul><li>Phases of digital forensics</li><li>Types of digital forensics</li><li>Procedure of evidence acquisition</li><li>Windows forensics</li><li>Solving a forensics case</li></ul></div>

## Digital Forensics Methodology

<div><p>The digital forensics team has various cases requiring different
tools and techniques. However, the National Institute of Standards and Technology (NIST) defines a general process for every case. The NIST works on defining frameworks for different areas of technology, including cyber security, where they introduce the process of digital forensics in four phases.</p><p><img alt="Arrow showing the four phases Collection, Examination, Analysis, and Reporting." src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1721898813933.png"/><br/></p><ol><li><strong>Collection:</strong> The first phase of digital forensics is
data collection. Identifying all the devices from which the data can be
collected is essential. Usually, an investigator can find personal
computers, laptops, digital cameras, USBs, etc., on the crime scene. It
is also necessary to ensure the original data is not tampered with while
collecting the evidence and to maintain a proper document containing the
collected items’ details. We will also be discussing the
evidence-acquisition procedures in the upcoming tasks.</li><li><strong>Examination:</strong> The collected data may overwhelm
investigators due to its size. This data usually needs to be filtered,
and the data of interest needs to be extracted. For example, as an investigator, you collected all the media files from a digital camera on the crime scene.
You may only require some of the media as you are concerned with the
media recorded on a specific date and time. So, in the examination
phase, you would filter the media files of the
required time and move them to the next phase. Similarly, you may only
need the data of a specific user from a system containing numerous user
accounts. The examination phase helps you filter this particular data
for analysis.</li><li><strong>Analysis:</strong> This is a critical phase. The
investigators now have to analyze the data by correlating it with
multiple pieces of evidence to draw conclusions. The analysis depends
upon the case scenario and available data. The analysis aims to extract
the activities relevant to the case chronologically.</li><li><strong>Reporting:</strong> In the last phase of digital forensics,
a detailed report is prepared. This report contains the investigation’s
methodology and detailed findings from the collected evidence. It may
also contain recommendations. This report is presented to law
enforcement and executive management. It is important to include
executive summaries as part of the report, considering the level of
understanding of all the receiving parties.</li></ol><p>As part of the collection phase, we saw that various pieces of
evidence can be found at the crime scene. Analyzing these multiple
categories of evidence requires various tools and techniques. There are
different types of digital forensics, all with their own collection and
analysis methodologies. Some of the most common types are listed
below.</p><p><img alt="The different fields of digital forensics around it." src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1719849921657.png"/><br/></p><ul><li><strong>Computer forensics:</strong> The most common type of digital
forensics is computer forensics, which concerns investigating computers,
the devices most commonly used in crimes.</li><li><strong>Mobile forensics:</strong> Mobile forensics involves
investigating mobile devices and extracting evidence such as call
records, text messages, GPS locations, and more.</li><li><strong>Network forensics:</strong> This area of forensics covers
investigation beyond individual devices. It includes the whole network.
The majority of the evidence found in networks is the network traffic
logs.</li><li><strong>Database forensics:</strong> Many critical data is stored in
dedicated databases. Database forensics investigates any intrusion into
these databases that results in data modification or exfiltration.</li><li><strong>Cloud forensics:</strong> Cloud forensics is the type of
forensics that involves investigating data stored on cloud
infrastructure. This type of forensics sometimes gets tricky for the
investigators as there is little evidence on cloud infrastructures.</li><li><strong>Email forensics:</strong> Email, the most common
communication method between professionals, has become an important part
of digital forensics. Emails are investigated to determine whether they
are part of phishing or fraudulent campaigns.</li></ul></div>

## Evidence Acquisition

<div><p>Acquiring evidence is a critical job. The forensics team must collect
all the evidence securely without tampering with the original data.
Evidence acquisition methods for digital devices depend on the type of
digital device. However, some general practices must be followed while
the evidence is acquired. Let’s discuss some of the important ones.</p><h3>Proper Authorization</h3><p>The forensics team should obtain authorization from the relevant
authorities before collecting any data. Evidence collected without prior
approval may be deemed inadmissible in court. Forensic evidence contains
private and sensitive data of an organization or individual. Proper
authorization before collecting this data is essential for investigating
according to the limits of the law.</p><p><img alt="An authorization document." src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1719850052883.png"/><br/></p><h3>Chain of Custody</h3><p>Imagine that a team of investigators collects all the evidence from
the crime scene, and some of the evidence goes missing after a few days,
or there is any change in the evidence. No individual can be held
accountable in this scenario because there is no proper process for
documenting the evidence owners. This problem can be solved by
maintaining a chain of custody document. A chain of custody is a formal
document containing all the details of the evidence. Some of the key
details are listed below:</p><ul><li>Description of the evidence (name, type).</li><li>Name of individuals who collected the evidence.</li><li>Date and time of evidence collection.</li><li>Storage location of each piece of evidence.</li><li>Access times and the individual record who accessed the evidence.</li></ul><p>This creates a proper trail of evidence and helps preserve it. The
chain of custody document can be used to prove the integrity and
reliability of the evidence admitted in court. A sample chain of custody
can be downloaded from <strong><a href="https://www.nist.gov/document/sample-chain-custody-formdocx">here</a></strong>.</p><h3>Use of Write Blockers</h3><p>Write blockers are an essential part of the digital forensics team’s
toolbox. Suppose you are collecting evidence from a suspect’s hard drive
and attaching the hard drive to the forensic workstation. While the
collection occurs, some background tasks in the forensic workstation may alter the timestamps of the files on the hard drive. This can cause
hindrances during the analysis, ultimately producing incorrect results.
Suppose the data was collected from the hard drive using a write blocker instead in the same scenario. This time, the suspect’s hard drive would remain
in its original state as the write blocker can block any evidence
alteration actions.</p><p><img alt="A write blocker." src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1719477004541"/><br/></p></div>

## Windows Forensics

<div><p>The most common types of evidence collected from crime scenes are desktop computers and laptops, as most criminal activity involves a
personal system. These devices have different operating systems running
on them. In this task, we will discuss the evidence acquisition and
analysis of the Windows operating system, which is a very common
operating system that has been investigated in several cases.</p><p>As part of the data collection phase, forensic images of the Windows
operating system are taken. These forensic images are bit-by-bit copies
of the whole operating system. Two different categories of forensic
images are taken from a Windows operating system.</p><ul><li><p><strong>Disk image:</strong> The disk image contains all the data
present on the storage device of the system (HDD, SSD, etc.). This
data is non-volatile, meaning that the disk data would survive even
after a restart of the operating system. For example, all the files like media, documents, internet browsing history, and more.</p></li><li><p><strong>Memory image:</strong> The memory image contains the data
inside the operating system’s RAM. This memory is volatile, meaning the
data will get lost after the system is powered off or restarted. For example, to capture open files, running processes, current network connections, etc., the memory image should be prioritized and taken first from the suspect’s operating system; otherwise, any restart or shutdown of the system would
result in all the volatile data getting deleted. While carrying out
digital forensics on a Windows operating system, disk and memory images
are very important to collect.</p></li></ul><p>Let’s discuss some popular tools used for disk and memory image
acquisition and analysis of the Windows operating system.</p><p><strong>FTK Imager:</strong> FTK Imager is a widely used tool for
taking disk images of Windows operating systems. It offers a
user-friendly graphical interface for creating the image in various
formats. This tool can also analyze the contents of a disk image. It can
be used for both acquisition and analysis purposes.</p><p><img alt="The logo of FTK Imager tool." src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1719850244263.png"/><br/></p><p><strong>Autopsy:</strong><a href="https://www.autopsy.com/">Autopsy</a> is a popular open-source digital forensics platform. An investigator can import an acquired disk image into this tool, and the tool will conduct an extensive analysis of the image. It offers various features during image analysis, including
keyword search, deleted file recovery, file metadata, extension mismatch
detection, and many more.</p><p><img alt="The logo of Autopsy tool." src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1719850243926.png"/><br/></p><p><strong>DumpIt:</strong><a href="https://www.toolwar.com/2014/01/dumpit-memory-dump-tools.html">DumpIt </a>offers the utility of taking a memory
image from a Windows operating system. This tool creates memory images
using a command-line interface and a few commands. The memory image can
also be taken in different formats.</p><p><strong>Volatility:</strong><a href="https://volatilityfoundation.org/">Volatility</a> is a powerful open-source
tool for analyzing memory images. It offers some extremely useful
plugins. Each artifact can be analyzed using a specific plugin. This
tool supports various operating systems, including Windows, Linux,
macOS, and Android.</p><p><img alt="The logo of Volatility tool." src="https://cdn-images.tryhackme.com/user-uploads/6645aa8c024f7893371eb7ac/room-content/6645aa8c024f7893371eb7ac-1719850244224.png"/><br/></p><p><strong>Note:</strong> Various other tools are also used to acquire
and analyze disk and memory images of the Windows operating system.</p></div>

## Practical Example of Digital Forensics

<div><p>Everything we do on our digital devices, from smartphones to computers, leaves traces. Let’s see how we can use this in the subsequent investigation.</p><p>Our cat, Gado, has been kidnapped. The kidnapper has sent us a document with their requests in MS Word Document format. We have converted the document to PDF format and extracted the image from the MS Word file for your convenience.</p><p>You can download the attached file below to your local machine for inspection.
</p><p>However, for your convenience we have added the files to the AttackBox. To follow along, press the <b>Start AttackBox</b> button on top of the page. The AttackBox will open in split view. In case it is not showing up, you can press the <b>Show Split View</b> button on top of the page. Once started, open a new terminal and navigate to the <code>/root/Rooms/introdigitalforensics</code> directory as shown below. In the following terminal output, we changed to the directory containing the case files.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">root@CyberLab</span><span class="token punctuation">:</span><span class="token path">~</span></span><span class="token shell-symbol important">#</span><span class="token bash language-bash"><span class="token builtin class-name">cd</span> /root/Rooms/introdigitalforensics</span></span></code></pre></div></div><br/><p>When you create a text file, <code>TXT</code>, some metadata gets saved by the operating system, such as file creation date and last modification date. However, much information gets kept within the file’s metadata when you use a more advanced editor, such as MS Word. There are various ways to read the file metadata; you might open them within their official viewer/editor or use a suitable forensic tool. Note that exporting the file to other formats, such as <code>PDF</code>, would maintain most of the metadata of the original document, depending on the PDF writer used.</p><p>Let’s see what we can learn from the PDF file. We can try to read the metadata using the program <code>pdfinfo</code>. Pdfinfo displays various metadata related to a PDF file, such as title, subject, author, creator, and creation date. (The AttackBox already has <code>pdfinfo</code> installed; however, if you are using Kali Linux and don’t have <code>pdfinfo</code> installed, you can install it using <code>sudo apt install poppler-utils</code>.) Consider the following example of using <code>pdfinfo DOCUMENT.pdf:</code></p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">root@CyberLab</span><span class="token punctuation">:</span><span class="token path">~</span></span><span class="token shell-symbol important">#</span><span class="token bash language-bash">pdfinfo DOCUMENT.pdf </span></span><span class="token output">Creator:        Microsoft® Word for Office 365
Producer:       Microsoft® Word for Office 365
CreationDate:   Wed Oct 10 21:47:53 2018 EEST
ModDate:        Wed Oct 10 21:47:53 2018 EEST
Tagged:         yes
UserProperties: no
Suspects:       no
Form:           none
JavaScript:     no
Pages:          20
Encrypted:      no
Page size:      595.32 x 841.92 pts (A4)
Page rot:       0
File size:      560362 bytes
Optimized:      no
PDF version:    1.7</span></code></pre></div></div><br/><p>The PDF metadata clearly shows that it was created using MS Word for Office 365 on October 10, 2018.</p><h3>Photo EXIF Data</h3><p>EXIF stands for Exchangeable Image File Format; it is a standard for saving metadata to image files. Whenever you take a photo with your smartphone or with your digital camera, plenty of information gets embedded in the image. The following are examples of metadata that can be found in the original digital images:</p><ul><li>Camera model / Smartphone model</li><li>Date and time of image capture</li><li>Photo settings such as focal length, aperture, shutter speed, and ISO settings</li></ul><p>Because smartphones are equipped with a GPS sensor, finding GPS coordinates embedded in the image is highly probable. The GPS coordinates, i.e., latitude and longitude, would generally show the place where the photo was taken.</p><p>There are many online and offline tools to read the EXIF data from images. One command-line tool is <code>exiftool</code>. ExifTool is used to read and write metadata in various file types, such as JPEG images. The AttackBox already has <code>exiftool</code> installed; however, if you are using Kali Linux and don’t have <code>exiftool</code> installed, you can install it using <code>sudo apt install libimage-exiftool-perl</code>. In the following terminal window, we executed <code>exiftool IMAGE.jpg</code> to read all the EXIF data embedded in this image.</p><div class="terminal-container"><div class="terminal-content"><div class="terminal-top">
            Terminal
        </div><pre class="terminal-code language-shell-session"><code class="language-shell-session"><span class="token command"><span class="token info punctuation"><span class="token user">root@CyberLab</span><span class="token punctuation">:</span><span class="token path">~</span></span><span class="token shell-symbol important">#</span><span class="token bash language-bash">exiftool IMAGE.jpg</span></span><span class="token output">[...]
GPS Position : 51 deg 31' 4.00" N, 0 deg 5' 48.30" W
[...]</span></code></pre></div></div><br/><p>If you take the above coordinates and search one of the online maps, you will learn more about this location. Searching <a href="https://www.bing.com/maps">Microsoft Bing Maps</a> or <a href="https://www.google.com/maps">Google Maps</a> for <code>51 deg 30' 51.90" N, 0 deg 5' 38.73" W</code> reveals the street where the photo was taken. Note that for the search to work, we had to replace <code>deg</code> with <code>°</code> and remove the extra white space. In other words, we typed <code>51°30'51.9"N 0°05'38.7"W</code> in the map search bar.</p></div>
