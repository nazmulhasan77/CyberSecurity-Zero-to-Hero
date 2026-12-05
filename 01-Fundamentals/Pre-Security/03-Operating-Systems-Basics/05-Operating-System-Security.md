Skip to main content
- 

Dashboard
- 

Learn
- 

Practice
- 

Compete
- 

AoC77

224
- 
- 
- 
- 
# Operating System Security
Premium room

This room introduces users to operating system security and demonstrates SSH authentication on Linux.

easy

60 min

249,072Share your achievementStart AttackBoxHelpSave Room4073 RecommendConnectivityOptionsRoom completed: 100%
###  Task 1Introduction to Operating System Security

Every day you use a smartphone or a laptop or almost any type of computer, you interact directly or indirectly with an operating system. Operating systems include MS Windows, macOS, iOS, Android, Chrome OS, and Linux. But what is an operating system? To define an operating system, we need to visit one computer term: hardware.

Computer hardware refers to all the computer parts and peripherals that you can touch with your hand. Hardware includes the screen, the keyboard, the printer, the USB flash memory, and the motherboard. As shown in the figure below, the motherboard contains many components, in particular, a central processing unit (CPU) and memory chips (RAM). Although not shown in the image below, the motherboard is usually connected to a storage device (HDD or SSD).

The desktop board is the main part of a computer, and all the other pieces of hardware from keyboard and mouse to screen and printer connect to it. However, hardware components by themselves are useless if you want to run your favorite programs and applications. We need an Operating System to control and “drive” them.

The Operating System (OS) is the layer sitting between the hardware and the applications and programs you are running. Example programs you would use daily might include a web browser, such as Firefox, Safari, and Chrome, and a messaging app, such as Signal, WhatsApp, and Telegram. All the programs and applications cannot run directly on the computer hardware; however, they run on top of the operating system. The operating system allows these programs to access the hardware according to specific rules.

Some operating systems are designed to run on laptops and personal desktops, such as MS Windows 11 and macOS. Other operating systems are designed specifically for smartphones, such as Android and iOS. There are also operating systems intended for servers; examples include MS Windows Server 2022, IBM AIX, and Oracle Solaris. Finally, there are operating systems that you can use on a personal computer and server; one example is Linux. The image below shows the popularity of the different operating systems used to browse the Internet according to Statcounter based on the data collected during January 2022.

Your smartphone might be running Android or iOS, and you might have plenty of private data on it. Examples include:
- Private conversations with your family and friends
- Private photos with family and friends
- Email client that you use for personal and work communications
- Passwords saved in the web browser (or even in notes)
- E-banking apps

The list of confidential and private data goes on. You don’t want someone you don’t trust to open your phone and go through your photos, conversations, and apps. Hence, you need to secure your phone and its operating system.

The same goes for your laptop or computer running MS Windows, macOS, or Linux. Your computer will most likely contain plenty of information such as:
- Confidential files related to your work or university
- Private personal files, such as a copy of your ID or passport
- Email programs, such as MS Outlook and Mozilla Thunderbird
- Passwords saved in web browsers and other apps
- Copy of digital camera and smartphone photos

The list can get very long, depending on the type of user. And considering the nature of the saved data, you want to ensure that your data is secure. When we talk about security, we should think of protecting three things:
- Confidentiality: You want to ensure that secret and private files and information are only available to intended persons.
- Integrity: It is crucial that no one can tamper with the files stored on your system or while being transferred on the network.
- Availability: You want your laptop or smartphone to be available to use anytime you decide to use it.

In the next task, we will discuss common attacks against these security pillars.Answer the questions below

Which of the following is not an operating system?
- AIX
- Android
- Chrome OS
- Solaris
- ThunderbirdCorrect Answer
###  Task 2Common Examples of OS Security

As we mentioned in the previous task, security is concerned with attacks against:
- Confidentiality
- Integrity
- Availability

In this room, we will focus on three weaknesses targeted by malicious users:

- Authentication and Weak Passwords
- Weak File Permissions
- Malicious Programs
### Authentication and Weak Passwords

Authentication is the act of verifying your identity, be it a local or a remote system. Authentication can be achieved via three main ways:
- Something you know, such as a password or a PIN code.
- Something you are, such as a fingerprint.
- Something you have, such as a phone number via which you can receive an SMS message.

Since passwords are the most common form of authentication, they are also the most attacked. Many users tend to use easy-to-guess passwords or the same password on many websites. Moreover, some users rely on personal details such as date of birth and name of their pet, thinking that this is easy to remember and unknown to attackers. However, attackers are aware of this tendency among users.

The National Cyber Security Centre (NCSC) has published a list of the 100,000 most common passwords. Let’s look at the top 20 passwords in the table below.RankPassword112345621234567893qwerty4password51111116123456787abc123812345679password11012345111234567890121231231300000014iloveyou151234161q2w3e4r5t17qwertyuiop1812319monkey20dragon

We can see that 123, 1234, 12345, …, 123456789, and 1234567890 are on the list. Dictionary words such as password, iloveyou, monkey, and dragon are commonly used. Words not in the dictionary include qwerty, qwertyuiop, and 1q2w3e4r5t; these seemingly complex passwords are very predictable as they follow the keyboard layout.

In brief, if the attacker can guess the password of any of your online accounts, such as your email or social media account, they will be able to gain access to your private data. Therefore, it is vital that you choose complex passwords and use different passwords with different accounts.

A quick caution before the question below. None of these four choices is a password you should rely on. The question only asks which one does not appear on the top 20 list and is not a simple keyboard pattern. In real life, a good password is long, unique, and often a passphrase of several unrelated words, stored in a password manager. A word with some letters swapped for numbers, such as LearnM00r, can still be cracked quickly because attackers try those swaps first.
### Weak File Permissions

Proper security dictates the principle of least privilege. In a work environment, you want any file accessible only by those who need to access it to get work done. On a personal level, if you are planning a trip with family or friends, you might want to share all the files related to the trip plan with those going on that trip; you don’t want to share such files publicly. That’s the principle of least privilege, or in simpler terms, “who can access what?”

Weak file permissions make it easy for the adversary to attack confidentiality and integrity. They can attack confidentiality as weak permissions allow them to access files they should not be able to access. Moreover, they can attack integrity as they might modify files that they should not be able to edit.
### Access to Malicious Programs

The last example we will consider is the case of malicious programs. Depending on the type of malicious program, it can attack confidentiality, integrity, and availability.

Some types of malicious programs, such as Trojan horses, give the attacker access to your system. Consequently, the attacker would be able to read your files or even modify them.

Some types of malicious programs attack availability. One such example is ransomware. Ransomware is a malicious program that encrypts the user's files. Encryption makes the file(s) unreadable without knowing the encryption password; in other words, the files become gibberish without decryption (reversing the encryption). The attacker offers the user the ability to restore availability, i.e., regain access to their original files: they would give them the encryption password if the user is willing to pay the “ransom.”Answer the questions below

Which of these four passwords is the hardest to guess based on the top 20 list above?
- iloveyou
- 1q2w3e4r5t
- LearnM00r
- qwertyuiopCorrect Answer
###  Task 3Practical Example of OS SecurityTask includes a deployable machine

### Set up your virtual environment
To successfully complete this room, you'll need to set up your virtual environment. This involves starting both your AttackBox (if you're not using your VPN) and Lab Machines, ensuring you're equipped with the necessary tools and access to tackle the challenges ahead.Attacker machineStatus:OffStart AttackBoxLab machineStatus:OffStart Lab Machine

In one typical attack, the attacker seeks to gain access to a remote system. We can accomplish this attack by tricking the target into running a malicious file or by obtaining a username and a password. We will focus on the latter. After discovering a username, we will try to “guess” the password; furthermore, we will try to escalate our privileges to a system administrator. This account is called `root` on Android, Apple, and Linux systems. While, on MS Windows systems, this account is called `administrator`. The accounts `root` and `administrator` have complete unrestricted access to a system.

In this task, we will try to hack into a Linux system. We assume that you have never used a Linux system before, and we will explain accordingly.

Start the AttackBox by clicking on the “Start AttackBox” button at the top left of the room. Start the attached machine by clicking on the green “Start Lab Machine” button at the top right of this task. It usually takes a minute or two to load fully. Once they are both ready, you should use the AttackBox, which should be taking the right half of your screen by now.

If you cannot see a terminal yet, look at the top of the room page. The blue Start AttackBox button sits at the top left, and the green Start Lab Machine button sits in this task at the top right. Press both, wait about two minutes, and the page splits in half: the room text stays on the left and the AttackBox desktop appears on the right. If the right half stays blank, press the split screen icon at the top of the page, or open the AttackBox in its own browser tab. Every command in this task goes into the terminal on the AttackBox. Sometimes a machine needs a second try, so if it is still blank after five minutes, terminate it and start it again.

On the AttackBox, start the terminal by clicking on the terminal icon shown in the image above. You will be writing all the commands you need on the terminal shown below.

We will cover the following Linux commands and explain them throughout this task.
- `whoami`
- `ssh USERNAME@MACHINE_IP`
- `ls`
- `cat FILENAME`
- `history`

We were hired to check the security of a certain company. When we visited our client’s office, we noticed a sticky note with two words: `sammie` and `dragon` on one of the screens. Let’s see if `dragon` is Sammie’s password on the lab machine `MACHINE_IP`. From the AttackBox’s terminal, we will try to log in to Sammie’s account by executing `ssh sammie@MACHINE_IP`. The remote system will ask you to provide `sammie`’s password, `dragon`.

The first time we connect to a server over SSH, we will get a warning about the server’s authenticity and SSH key. We need to answer “Are you sure you want to continue connecting (yes/no)?” with yes.

Please note the following when entering the password over SSH. When you log in via SSH, you won't see that you are typing the password. In other words, when you are typing the SSH password, you won't see stars, dots, or any indicator on the screen that the password is being typed. However, the system still receives the password you are entering.

If a password seems to be rejected, work through this short checklist. First, make sure you typed the IP address with dots, for example 10.10.10.10, not dashes. Second, type the password slowly and press Enter once; you will not see any characters, and that is normal. Third, passwords are case sensitive, and symbols such as the exclamation mark need the Shift key. Fourth, click inside the terminal window before you type, since the keyboard only works when the terminal has focus. If you still get Permission denied, press Ctrl+C, run the ssh command again, and try once more.

The interaction on the AttackBox’s terminal is shown below. AttackBox Terminal 

```
           user@AttackBox# ssh sammie@MACHINE_IP
The authenticity of host 'MACHINE_IP (MACHINE_IP)' can't be established.
ECDSA key fingerprint is SHA256:IFP+sTfHTDm72Ta2zfK9XjKASr30+ya4ic/ApEIziio.
Are you sure you want to continue connecting (yes/no)? yes
Warning: Permanently added 'MACHINE_IP' (ECDSA) to the list of known hosts.
sammie@MACHINE_IP's password: 
Welcome to Ubuntu 20.04.4 LTS (GNU/Linux 5.4.0-100-generic x86_64)

 * Documentation:  https://help.ubuntu.com
 * Management:     https://landscape.canonical.com
 * Support:        https://ubuntu.com/advantage

  System information as of Tue  1 Mar 13:20:32 UTC 2022

  System load:  0.03              Processes:              216
  Usage of /:   51.8% of 6.53GB   Users logged in:        1
  Memory usage: 17%               IPv4 address for ens33: MACHINE_IP
  Swap usage:   0%

 * Super-optimized for small spaces - read how we shrank the memory
   footprint of MicroK8s to make it the smallest full K8s around.

   https://ubuntu.com/blog/microk8s-memory-optimisation

0 updates can be applied immediately.

Last login: Tue Mar  1 09:46:11 2022 from MACHINE_IP
        
```

Amazing! It worked! Let’s confirm that we are logged in as Sammie using the `whoami` (who am I?) command, which should return `sammie`.

To list the files in the current directory, we can use `ls`, short for list. This command will show all the files in the current directory unless they are hidden.

If you want to display the contents of any text file, you can use the command `cat FILENAME`, short for concatenate. This command will print the contents of the file on the screen.

In the terminal below, we see the usage of the four commands: `ssh`, `whoami`, `ls`, and `cat`. Please follow along from the AttackBox’s terminal. AttackBox Terminal 

```
           user@AttackBox# ssh sammie@MACHINE_IP
sammie@MACHINE_IP's password:
Welcome to Ubuntu 20.04.4 LTS (GNU/Linux 5.4.0-100-generic x86_64)

[...]

Last login: Tue Mar  1 14:45:53 2022 from 10.20.30.1
sammie@beginner-os-security:~$ whoami
sammie
sammie@beginner-os-security:~$ ls
country.txt  draft.md  icon.png  password.txt  profile.jpg
sammie@beginner-os-security:~$ cat draft.md 
# Operating System Security

Reusing passwords means that your password for other sites becomes exposed if one service is hacked.
sammie@beginner-os-security:~$
        
```

In our brief introduction to Linux, the last command that we will cover is `history`. This command prints the commands used by the user.

How would an attacker learn that other accounts exist? In a real engagement, names often come from a login screen, an email signature, a staff directory, or a conversation with the client. Once you are logged in as sammie, you can also list the home directory with `ls /home`, which shows one folder for each user account on the machine. For this exercise, we already know the two usernames from our visit to the client, so you can go straight to guessing their passwords.

We have learned about two other usernames that can access the attached machine. They are:
- `johnny`
- `linda`

We know that both of these users have little regard for cybersecurity best practices. We can use several ways to guess the passwords for these two users. Here we list two approaches:
- If you are not logged in as `sammie` or any other user, you can use `ssh johnny@MACHINE_IP` and manually try one password after the next to see which password works for `johnny`.
- If you are logged in as `sammie` or any other user, you can use `su - johnny` and manually try one password after the next to see which password works for `johnny`.Answer the questions below

Open the top 20 password table in Task 2 and take the first seven passwords. Log in as johnny with ssh johnny@MACHINE_IP and try them one at a time until one works. Which password from those seven opens johnny's account?Correct Answer

Once you are logged in as Johnny, use the command `history` to check the commands that Johnny has typed. We expect Johnny to have mistakenly typed the `root` password instead of a command. What is the root password?Correct Answer

While logged in as johnny, run su - root and enter the root password you found in the previous question. When your prompt changes to root, run ls /root to see the files, then cat /root/flag.txt. What is the content of the file?Correct Answer
## How likely are you to recommend this room to others?
12345678910Submit now
