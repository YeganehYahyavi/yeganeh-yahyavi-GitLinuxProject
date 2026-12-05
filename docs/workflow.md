Data Engineering Pipeline - Workflow Documentation

PROJECT OVERVIEW

This project demonstrates Git workflows, Linux operations, and data processing using Python. The pipeline reads event logs from a CSV file, validates the data, and generates a daily summary report.

SYSTEM INFORMATION

Before starting, record your system details:

Hostname: (run: hostnamectl)

OS: (run: cat /etc/os-release)

Kernel Version: (run: uname -r)

Disk Space: (run: df -h)

Memory: (run: free -h)

Uptime: (run: uptime)

PROJECT STRUCTURE

data/

    events.csv: Sample event log data with 20+ rows

src/

    process_logs.py: Main Python script for data processing

output/

    daily_summary.csv: Generated summary report

docs/

    workflow.md: This documentation file

Dockerfile: Container configuration

README.md: Project readme

.gitignore: Git ignore rules

GIT WORKFLOW STEPS

    Initialize Repository
        Run: git init
        Configure user: git config user.name “Yeganeh Yahyavi”
        Configure email: git config user.email “yahyaviyeganeh78@gmail.com”

    Create Branches
        Main branch for stable code
        Feature branches for new features (feature/log-processor)
        Documentation branches (docs/project-guide)

    Make Commits
        Commit data setup: git commit -m “data: add event logs”
        Commit code changes: git commit -m “feat: add processing logic”
        Commit documentation: git commit -m “docs: add workflow guide”

    Merge Branches
        Switch to main: git switch main
        Merge feature: git merge feature/log-processor
        Resolve conflicts if needed

    Push to GitHub
        Add remote: git remote add origin https://github.com/YeganehYahyavi/yeganeh-yahyavi-GitLinuxProject
        Push to GitHub: git push -u origin main

PYTHON SCRIPT EXECUTION

    Activate virtual environment:

    source .venv/bin/activate

    Run the processor:

    python src/process_logs.py

    Check output:

    cat output/daily_summary.csv

EXPECTED OUTPUT FORMAT

The output CSV should contain:

service,total_events,error_events,avg_duration_ms

api,8,2,185.5

worker,5,2,275.0

database,4,2,562.5

DOCKER EXECUTION

    Build image:

    docker build -t data-pipeline:latest .

    Run container:

    docker run data-pipeline:latest

    Extract output:

    docker run --volume ./output:/app/output data-pipeline:latest

COMMON GIT COMMANDS REFERENCE

git status - Check current status

git log - View commit history

git branch - List branches

git switch <branch> - Switch branches

git merge <branch> - Merge branches

git add . - Stage all changes

git commit -m “message” - Create commit

git push - Push to remote

git pull - Pull from remote

TROUBLESHOOTING

Issue: Python script not found

Solution: Ensure you are in the correct directory and have activated the virtual environment

Issue: CSV parsing error

Solution: Check that CSV headers match the script expectations

Issue: Merge conflict

Solution: Edit the conflicted file, resolve differences, and commit

DELIVERABLES CHECKLIST

Complete all items before submission:

    Project repository created on GitHub
    All project files committed and pushed
    Data folder contains 20+ valid CSV rows
    Python script validates and processes data correctly
    Docker builds successfully
    docs/workflow.md contains this documentation
    README.md has usage instructions
    .gitignore prevents Python cache files from being committed
    Multiple branches created and merged successfully
    At least one merge conflict resolved manually


#hostnamectl

 Static hostname: yegiyah
       Icon name: computer-container
         Chassis: container
      Machine ID: f50feec2bb29418bbe0619f5fa6e8216
         Boot ID: ecf4201666a84d1e90ff6aea21524670
  Virtualization: wsl
Operating System: Ubuntu 22.04 LTS
          Kernel: Linux 6.18.58.1-microsoft-standard-WSL2
    Architecture: x86-64

#cat /etc/os-release

PRETTY_NAME="Ubuntu 22.04 LTS"
NAME="Ubuntu"
VERSION_ID="22.04"
VERSION="22.04 LTS (Jammy Jellyfish)"
VERSION_CODENAME=jammy
ID=ubuntu
ID_LIKE=debian
HOME_URL="https://www.ubuntu.com/"
SUPPORT_URL="https://help.ubuntu.com/"
BUG_REPORT_URL="https://bugs.launchpad.net/ubuntu/"
PRIVACY_POLICY_URL="https://www.ubuntu.com/legal/terms-and-policies/privacy-policy"
UBUNTU_CODENAME=jammy

#uname -r

6.18.58.1-microsoft-standard-WSL2

#df -h

Filesystem      Size  Used Avail Use% Mounted on
none            3.9G     0  3.9G   0% /usr/lib/modules/6.18.58.1-microsoft-standard-WSL2
/dev/sdb         97M   97M     0 100% /usr/src/linux-headers-6.18.58.1-microsoft-standard-WSL2
none            3.9G  4.0K  3.9G   1% /mnt/wsl
drivers         414G  297G  117G  72% /usr/lib/wsl/drivers
/dev/sdd        251G  6.2G  232G   3% /
none            3.9G   36K  3.9G   1% /mnt/wslg
none            3.9G     0  3.9G   0% /usr/lib/wsl/lib
rootfs          3.9G  3.4M  3.9G   1% /init
none            3.9G  908K  3.9G   1% /run
none            3.9G     0  3.9G   0% /run/lock
none            3.9G     0  3.9G   0% /run/shm
none            3.9G  432K  3.9G   1% /mnt/wslg/versions.txt
none            3.9G  432K  3.9G   1% /mnt/wslg/doc
C:\             414G  297G  117G  72% /mnt/c
D:\             932G  560G  372G  61% /mnt/d
snapfuse         45M   45M     0 100% /snap/snapd/15904
snapfuse         62M   62M     0 100% /snap/core20/1494
snapfuse         80M   80M     0 100% /snap/lxd/22923
tmpfs           786M  8.0K  786M   1% /run/user/1000

#free -h
               total        used        free      shared  buff/cache   available
Mem:           7.7Gi       340Mi       7.1Gi       4.0Mi       214Mi       7.2Gi
Swap:          2.0Gi          0B       2.0Gi

#uptime

 13:38:47 up 10 min,  1 user,  load average: 0.12, 0.09, 0.02


#top -bn1 | head -20

top - 09:48:17 up  6:29,  2 users,  load average: 0.18, 0.10, 0.33
Tasks:  46 total,   1 running,  45 sleeping,   0 stopped,   0 zombie
%Cpu(s):  0.0 us,  0.5 sy,  0.0 ni, 98.9 id,  0.0 wa,  0.0 hi,  0.5 si,  0.0 st
MiB Mem :   7858.8 total,   6202.9 free,   1013.1 used,    642.7 buff/cache
MiB Swap:   2048.0 total,   2048.0 free,      0.0 used.   6672.3 avail Mem 

    PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
      1 root      20   0  167800  11300   6388 S   0.0   0.1   0:27.22 systemd
      2 root      20   0    3820   2652   2520 S   0.0   0.0   0:00.20 init-systemd(Ub
      3 root      20   0    3680   2224   2120 S   0.0   0.0   0:00.00 init-watcher
      8 root      20   0    4420   2780   2316 S   0.0   0.0   0:02.16 init
     97 root      20   0    4548   1624   1296 S   0.0   0.0   0:00.23 snapfuse
     98 root      20   0    4712   1524   1208 S   0.0   0.0   0:00.01 snapfuse
     99 root      20   0    4576   1596   1240 S   0.0   0.0   0:00.32 snapfuse
    287 message+  20   0    9132   5500   4272 S   0.0   0.1   0:02.64 dbus-daemon
    290 root      20   0   38904  21492  12092 S   0.0   0.3   0:00.11 networkd-dispat
    296 root      20   0   15504   7888   6872 S   0.0   0.1   0:00.79 systemd-logind
    335 root      20   0    7292   2888   2628 S   0.0   0.0   0:00.04 cron
    340 root      20   0  115908  24096  15316 S   0.0   0.3   0:00.06 unattended-upgr
    353 root      20   0    6180   2288   2156 S   0.0   0.0   0:00.00 agetty

#htop --no-color -d 1 | head -5
[?1049h[22;0;0t[1;50r(B[m[4l[?7h[?1h=[?25l[39;49m[?1006;1000h[39;49m(B[m[H[2J[2;5H0(B[0;1m[(B[0;2m[40X[2;47H0.0%(B[0;1m](B[m    3(B[0;1m[(B[0;2m[40X[2;98H0.0%(B[0;1m](B[m     6(B[0;1m[(B[0;2m[40X[2;150H0.0%(B[0;1m](B[m    9(B[0;1m[(B[0;2m[40X[2;201H0.0%(B[0;1m][3;5H(B[m1(B[0;1m[(B[0;2m[40X[3;47H0.0%(B[0;1m](B[m    4(B[0;1m[**************************************100.0%](B[m     7(B[0;1m[(B[0;2m[40X[3;150H0.0%(B[0;1m](B[m   10(B[0;1m[(B[0;2m[40X[3;201H0.0%(B[0;1m][4;5H(B[m2(B[0;1m[(B[0;2m[40X[4;47H0.0%(B[0;1m](B[m    5(B[0;1m[(B[0;2m[40X[4;98H0.0%(B[0;1m](B[m     8(B[0;1m[(B[0;2m[40X[4;150H0.0%(B[0;1m](B[m   11(B[0;1m[(B[0;2m[40X[4;201H0.0%(B[0;1m][5;3H(B[mMem(B[0;1m[|||||||||||||(B[m#********(B[0;2m[62X[5;91H1.03G/7.67G(B[0;1m](B[m   Tasks: (B[0;1m46(B[m, (B[0;7m53[39m(B[0;1m thr(B[m; (B[0;1m1(B[m running[6;3HSwp(B[0;1m[(B[0;2m[87X[6;94H0K/2.00G(B[0;1m](B[m   Load average: (B[0;1m0.20 (B[m0.11 (B[0;2m0.28 [7;106H(B[mUptime: (B[0;1m06:32:23
[9d(B[0;7m    PID USER      PRI  NI  VIRT   RES   SHR S CPU%▽MEM%   TIME+  Command                                                                                                                                           [10;1H      1 root       20   0  163M 11300  6388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35                                                                                                    [11;7H[39m(B[m2 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m820 (B[0;1m 2(B[m652 (B[0;1m 2(B[m520 S  0.0  0.0  0:00.20 /init[12;7H3 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m680 (B[0;1m 2(B[m224 (B[0;1m 2(B[m120 S  0.0  0.0  0:00.00 init-watcher[13;7H8 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m872 (B[0;1m 2(B[m472 (B[0;1m 2(B[m316 S  0.0  0.0  0:02.45 plan9 --control-socket 7 --log-level 4 --server-fd 8 --pipe-fd 10 --log-truncate[14;7H9 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m872 (B[0;1m 2(B[m472 (B[0;1m 2(B[m316 S  0.0  0.0  0:00.60 (B[0;1mplan9 --control-socket 7 --log-level 4 --server-fd 8 --pipe-fd 10 --log-truncate[15;6H(B[m10 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m820 (B[0;1m 2(B[m652 (B[0;1m 2(B[m520 S  0.0  0.0  0:00.01 (B[0;1m/init[16;6H(B[m97 (B[0;2mroot      (B[m 20   0 (B[0;1m 4(B[m548 (B[0;1m 1(B[m624 (B[0;1m 1(B[m296 S  0.0  0.0  0:00.23 snapfuse /var/lib/snapd/snaps/snapd_15904.snap /snap/snapd/15904 -o ro,nodev,allow_other,suid[17;6H98 (B[0;2mroot      (B[m 20   0 (B[0;1m 4(B[m712 (B[0;1m 1(B[m524 (B[0;1m 1(B[m208 S  0.0  0.0  0:00.01 snapfuse /var/lib/snapd/snaps/lxd_22923.snap /snap/lxd/22923 -o ro,nodev,allow_other,suid[18;6H99 (B[0;2mroot      (B[m 20   0 (B[0;1m 4(B[m576 (B[0;1m 1(B[m596 (B[0;1m 1(B[m240 S  0.0  0.0  0:00.32 snapfuse /var/lib/snapd/snaps/core20_1494.snap /snap/core20/1494 -o ro,nodev,allow_other,suid[19;5H287 (B[0;2mmessagebu (B[m 20   0 (B[0;1m 9(B[m132 (B[0;1m 5(B[m500 (B[0;1m 4(B[m272 S  0.0  0.1  0:02.64 @dbus-daemon --system --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only[20;5H290 (B[0;2mroot      (B[m 20   0 (B[0;1m38(B[m904 (B[0;1m21(B[m492 (B[0;1m12(B[m092 S  0.0  0.3  0:00.11 /usr/bin/python3 /usr/bin/networkd-dispatcher --run-startup-triggers[21;5H296 (B[0;2mroot      (B[m 20   0 (B[0;1m15(B[m504 (B[0;1m 7(B[m888 (B[0;1m 6(B[m872 S  0.0  0.1  0:00.79 /lib/systemd/systemd-logind[22;5H335 (B[0;2mroot      (B[m 20   0 (B[0;1m 7(B[m292 (B[0;1m 2(B[m888 (B[0;1m 2(B[m628 S  0.0  0.0  0:00.04 /usr/sbin/cron -f -P[23;5H340 (B[0;2mroot      (B[m 20   0 (B[0;1m 113M 24(B[m096 (B[0;1m15(B[m316 S  0.0  0.3  0:00.06 /usr/bin/python3 /usr/share/unattended-upgrades/unattended-upgrade-shutdown --wait-for-signal[24;5H353 (B[0;2mroot      (B[m 20   0 (B[0;1m 6(B[m180 (B[0;1m 2(B[m288 (B[0;1m 2(B[m156 S  0.0  0.0  0:00.00 /sbin/agetty -o -p -- \u --noclear tty1 linux[25;5H385 (B[0;2mroot      (B[m 20   0 (B[0;1m 113M 24(B[m096 (B[0;1m15(B[m316 S  0.0  0.3  0:00.00 (B[0;1m/usr/bin/python3 /usr/share/unattended-upgrades/unattended-upgrade-shutdown --wait-for-signal[26;4H(B[m1004 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m828 (B[0;1m 1(B[m496 (B[0;1m 1(B[m364 S  0.0  0.0  0:00.00 /init[27;4H1006 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m896 (B[0;1m 1(B[m564 (B[0;1m 1(B[m364 S  0.0  0.0  0:00.78 /init[28;4H1010 yegi_yah   20   0 (B[0;1m13(B[m424 (B[0;1m 9(B[m540 (B[0;1m 4(B[m000 S  0.0  0.1  0:01.00 -bash[29;4H1011 (B[0;2mroot      (B[m 20   0 (B[0;1m 7(B[m532 (B[0;1m 5(B[m152 (B[0;1m 4(B[m224 S  0.0  0.1  0:00.00 /bin/login -f[30;4H1154 yegi_yah   20   0 (B[0;1m17(B[m304 (B[0;1m10(B[m120 (B[0;1m 8(B[m188 S  0.0  0.1  0:00.75 /lib/systemd/systemd --user[31;4H1155 yegi_yah   20   0 (B[0;1m 166M  6(B[m592 (B[0;1m 1(B[m696 S  0.0  0.1  0:00.00 (sd-pam)[32;4H1166 yegi_yah   20   0 (B[0;1m37(B[m240 (B[0;1m 6(B[m552 (B[0;1m 5(B[m392 S  0.0  0.1  0:00.00 /usr/bin/pipewire[33;4H1167 yegi_yah   20   0 (B[0;1m21(B[m264 (B[0;1m 7(B[m004 (B[0;1m 5(B[m792 S  0.0  0.1  0:00.38 /usr/bin/pipewire-media-session[34;4H1171 yegi_yah   20   0 (B[0;1m12(B[m780 (B[0;1m 8(B[m944 (B[0;1m 3(B[m536 S  0.0  0.1  0:00.03 -bash[35;4H1180 (B[0;2mrtkit     (B[m 21 (B[0;2m  1 (B[0;1m 150M  3(B[m508 (B[0;1m 3(B[m200 S  0.0  0.0  0:01.34 /usr/libexec/rtkit-daemon[36;4H1181 (B[0;2mrtkit     (B[m 20   0 (B[0;1m 150M  3(B[m508 (B[0;1m 3(B[m200 S  0.0  0.0  0:00.19 (B[0;1m/usr/libexec/rtkit-daemon[37;4H(B[m1182 (B[0;2mrtkit     (B[m RT (B[0;2m  1 (B[0;1m 150M  3(B[m508 (B[0;1m 3(B[m200 S  0.0  0.0  0:01.14 (B[0;1m/usr/libexec/rtkit-daemon[38;4H(B[m1185 yegi_yah   20   0 (B[0;1m21(B[m264 (B[0;1m 7(B[m004 (B[0;1m 5(B[m792 S  0.0  0.1  0:00.00 (B[0;1m/usr/bin/pipewire-media-session[39;4H(B[m1201 yegi_yah   20   0 (B[0;1m 8(B[m436 (B[0;1m 4(B[m688 (B[0;1m 4(B[m208 S  0.0  0.1  0:00.01 /usr/bin/dbus-daemon --session --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only[40;4H1247 yegi_yah   20   0 (B[0;1m37(B[m240 (B[0;1m 6(B[m552 (B[0;1m 5(B[m392 S  0.0  0.1  0:00.00 (B[0;1m/usr/bin/pipewire[41;4H(B[m2591 (B[0;2mroot      (B[m 20   0 (B[0;1m 7(B[m480 (B[0;1m 5(B[m136 (B[0;1m 4(B[m220 S  0.0  0.1  0:00.00 /bin/login -f[42;4H2757 (B[0;2mroot      (B[m 20   0 (B[0;1m17(B[m300 (B[0;1m10(B[m028 (B[0;1m 8(B[m196 S  0.0  0.1  0:00.26 /lib/systemd/systemd --user[43;4H2758 (B[0;2mroot      (B[m 20   0 (B[0;1m 166M  6(B[m540 (B[0;1m 1(B[m632 S  0.0  0.1  0:00.00 (sd-pam)[44;4H2774 (B[0;2mroot      (B[m 20   0 (B[0;1m 9(B[m084 (B[0;1m 5(B[m228 (B[0;1m 3(B[m536 S  0.0  0.1  0:00.01 -bash[45;4H3488 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m836 (B[0;1m 1(B[m512 (B[0;1m 1(B[m364 S  0.0  0.0  0:00.02 /init[46;4H3493 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m896 (B[0;1m 1(B[m432 (B[0;1m 1(B[m224 S  0.0  0.0  0:00.00 /init[47;4H3494 yegi_yah   20   0 (B[0;1m 2(B[m896 (B[0;1m 1(B[m788 (B[0;1m 1(B[m684 S  0.0  0.0  0:00.02 sh[48;4H3668 (B[0;2mroot      (B[m 20   0 (B[0;1m 3(B[m904 (B[0;1m 1(B[m708 (B[0;1m 1(B[m492 S  0.0  0.0  0:00.01 /init[49;4H3669 (B[0;2mroot      (B[m 20   0 (B[0;1m1221M 24(B[m368 (B[0;1m17(B[m412 S  0.0  0.3  0:01.08 /mnt/wsl/docker-desktop/docker-desktop-user-distro proxy --distro-name Ubuntu-22.04 --docker-desktop-root /mnt/wsl/docker-desktop C:\Program Files[50;1HF1(B[0;7mHelp  [39m(B[mF2(B[0;7mSetup [39m(B[mF3(B[0;7mSearch[39m(B[mF4(B[0;7mFilter[39m(B[mF5(B[0;7mTree  [39m(B[mF6(B[0;7mSortBy[39m(B[mF7(B[0;7mNice -[39m(B[mF8(B[0;7mNice +[39m(B[mF9(B[0;7mKill  [39m(B[mF10(B[0;7mQuit                                                                                                                                   [?7l [?7h[H[39m(B[m[10;49r[10;1HM[1;50r[3;58H(B[0;2m[40X[3;98H0.0%[6;122H(B[0;1m18[7;121H4
[10d(B[0;7m  88817 yegi_yah   20   0  9172  4940  3448 R  9.8  0.1  0:00.01 htop --no-color -d 1                                                                                                                              [11;6H[39m(B[m[1K 1 (B[0;2mroot      (B[m 20   0 (B[0;1m 163M 11(B[m300 (B[0;1m 6(B[m388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35[K[H[10;49r[49;1H
[1;50r[10;1H(B[0;7m      1 root       20   0  163M 11300  6388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35                                                                                                    [49;4H[39m(B[m3669 (B[0;2mroot      (B[m 20   0 (B[0;1m1221M 24(B[m368 (B[0;1m17(B[m412 S  0.0  0.3  0:01.08 /mnt/wsl/docker-desktop/docker-desktop-user-distro proxy --distro-name Ubuntu-22.04 --docker-desktop-root /mnt/wsl/docker-desktop C:\Program Files[1;1H[10;49r[10;1HM[1;50r[3;58H(B[0;1m****[3;98H(B[0;2m9.1
[10d(B[0;7m  88817 yegi_yah   20   0  9172  4940  3448 R  9.8  0.1  0:00.02 htop --no-color -d 1                                                                                                                              [11;6H[39m(B[m[1K 1 (B[0;2mroot      (B[m 20   0 (B[0;1m 163M 11(B[m300 (B[0;1m 6(B[m388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35[K[H[10;49r[49;1H
[1;50r[3;58H(B[0;2m    [3;98H0.0
[10d(B[0;7m      1 root       20   0  163M 11300  6388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35                                                                                                    [49;4H[39m(B[m3669 (B[0;2mroot      (B[m 20   0 (B[0;1m1221M 24(B[m368 (B[0;1m17(B[m412 S  0.0  0.3  0:01.08 /mnt/wsl/docker-desktop/docker-desktop-user-distro proxy --distro-name Ubuntu-22.04 --docker-desktop-root /mnt/wsl/docker-desktop C:\Program Files[1;1H[3;58H(B[0;1m****[3;98H(B[0;2m9.1[H(B[m[3;58H(B[0;2m    [3;98H0.0[H(B[m[2;110H(B[0;1m####[2;150H(B[0;2m8.3[H(B[m[10;49r[10;1HM[1;50r[2;110H(B[0;2m    [2;150H0.0[3;58H(B[0;1m****[3;98H(B[0;2m9.1
[10d(B[0;7m  88817 yegi_yah   20   0  9172  4940  3448 R  9.8  0.1  0:00.03 htop --no-color -d 1                                                                                                                              [11;6H[39m(B[m[1K 1 (B[0;2mroot      (B[m 20   0 (B[0;1m 163M 11(B[m300 (B[0;1m 6(B[m388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35[K[H[10;49r[49;1H
[1;50r[3;58H(B[0;2m    [3;98H0.0
[10d(B[0;7m      1 root       20   0  163M 11300  6388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35                                                                                                    [49;4H[39m(B[m3669 (B[0;2mroot      (B[m 20   0 (B[0;1m1221M 24(B[m368 (B[0;1m17(B[m412 S  0.0  0.3  0:01.08 /mnt/wsl/docker-desktop/docker-desktop-user-distro proxy --distro-name Ubuntu-22.04 --docker-desktop-root /mnt/wsl/docker-desktop C:\Program Files[1;1H[7;121H(B[0;1m5[H(B[m[10;49r[10;1HM[1;50r[10;1H(B[0;7m  88817 yegi_yah   20   0  9172  4940  3448 R  9.8  0.1  0:00.04 htop --no-color -d 1                                                                                                                              [11;6H[39m(B[m[1K 1 (B[0;2mroot      (B[m 20   0 (B[0;1m 163M 11(B[m300 (B[0;1m 6(B[m388 S  0.0  0.1  0:27.23 /lib/systemd/systemd --system --deserialize 35[K[H[20;49r[49;1H
[1;50r[2;7H(B[0;1m****[2;47H(B[0;2m9.1[2;161H(B[0;1m####[2;201H(B[0;2m9.1[3;58H(B[0;1m****[3;98H(B[0;2m9.1[10;3H(B[0;7m  287 messagebu[10;30H32  5500  4272 S  9.4[10;61H2.65 @dbus-daemon --system --address=systemd: --nofork --nopidfile --systemd-activation --syslog-only[49;4H[39m(B[m3669 (B[0;2mroot      (B[m 20   0 (B[0;1m1221M 24(B[m368 (B[0;1m17(B[m412 S  0.0  0.3  0:01.08 /mnt/wsl/docker-desktop/docker-desktop-user-distro proxy --distro-name Ubuntu-22.04 --docker-desktop-root /mnt/wsl/docker-desktop C:\Program Files[1;1H[10;19r[19;1H

##  Inspecting Changes with Git

### `git diff`
Compares the working directory with the staging area (index).
It shows modifications that have been made to tracked files but have not
yet been staged with `git add`. This is the command used to review edits
right after changing a file and before staging it.

### `git diff --staged`
Compares the staging area with the last commit. It shows the changes that
have been staged and will be included in the next `git commit`. After
staging a file, plain `git diff` reports nothing for it anymore, because
the working copy now matches the index.

### `git log --oneline --graph`
Displays the commit history in a compact one-line-per-commit format and
draws a graph of branch structure, so diverging and merging branches are
visible. Adding `--all` includes remote-tracking branches such as
`origin/main` in the same graph. It is the quickest way to see where the
current branch stands relative to other branches.

###`git show`
Displays the full details of a single commit: its hash, author, date,
message, and the complete diff it introduced. `git show HEAD` inspects
the most recent commit, and `git show <hash>` any earlier one. Unlike the
diff commands, it answers the question "what exactly did this commit
change?"


# File and Directory Permissions in Linux

In Linux, every file and directory carries a set of permission bits split into three groups: owner, group, and others. Each group has three bits — read (r), write (w), and execute (x) — but those bits mean different things depending on whether they apply to a file or a directory.

For a file, r lets you read its contents, w lets you modify or overwrite it, and x lets you run it as a program. A Python script needs x set before the shell can execute it directly; without it, you get a “Permission denied” error even if you can read the file.

For a directory, the same three bits take on different meanings. The r bit allows listing the directory’s contents with ls. The w bit allows creating, renaming, or deleting files inside the directory — not the directory itself. The x bit is the access bit: it allows entering the directory with cd and resolving path components through it. This distinction is subtle but important. If a directory has r but not x, you can list its filenames but cannot access anything inside. If it has x but not r, you can cd into it and open files whose names you already know, but ls will refuse to list them. Normal usage requires both r and x together — that is why directories are typically 755 while regular files are 644.

The w bit on a directory is what controls whether a user can delete or rename files inside it, regardless of the permissions on those files themselves. A file owned by root inside a directory you own and have w on can still be deleted by you, because deletion is a directory operation, not a file operation.

## Understanding HEAD, git revert, and git reset

**HEAD** is a pointer to the currently checked-out commit — usually the tip of
the active branch. `git status` shows whether HEAD is clean or has pending
changes; `git log` shows what commit it points to.

### git revert vs git reset

| | revert | reset |
|---|---|---|
| What it does | Creates a new commit that undoes a previous one | Moves HEAD (and branch pointer) backward |
| History | Preserved | Rewritten |
| Safe on pushed commits | Yes |  No |

**Safe rollback with revert:**
```bash
git log --oneline          # find the commit-id to undo
git revert <commit-id>     # a new "undo" commit is created
git log --oneline          # new commit appears at the top

## Why git commit --amend Changes the Hash

A commit's SHA-1 hash is derived from its content, timestamp, parent hash,
and message. Changing any of these — even just the message — produces a
completely new hash. `--amend` replaces the last commit with a new object;
the old one is discarded.

**Never amend a commit that has already been pushed** — remote history and
collaborators' histories will diverge.

## Remote Branch Tracking: fetch, pull, and push

**fetch** downloads new commits and updates remote-tracking branches
(e.g. `origin/main`) without touching your local branch. Use it to
inspect upstream changes before integrating them.

**pull** is `fetch` + `merge` in one step. It updates your local branch
with changes from the remote immediately.

**push** sends your local commits to the remote. The `-u` flag sets a
tracking relationship so future `git pull` and `git push` need no arguments.

**origin vs upstream**: when working with a fork, `origin` points to your
personal fork and `upstream` points to the original repository. Use
`git fetch upstream` to pull in changes from the source project, then
merge them into your local branch.

#docker images

Lists all Docker images stored locally on your machine, showing the repository name, tag, image ID, creation date, and size.

#docker ps -a

Lists all containers — both running and stopped — along with their IDs, names, status, and the image they were created from. Without -a it shows only currently running containers.

#docker logs <container>

Fetches and displays the stdout/stderr output of a container, useful for debugging what happened inside it during or after execution.

#docker inspect <container or image>

Returns a detailed JSON object with the full configuration and state of a container or image — network settings, mounts, environment variables, entrypoint, and more.

## DevOps Lifecycle

This project follows a lightweight DevOps cycle:

1. **Develop** — Code is written locally on a feature branch (e.g., `feature/log-processor`).
2. **Version** — Changes are committed with descriptive messages and tagged with semantic versions (e.g., `v1.0.0`) using `git tag`.
3. **Build** — The Docker image is built with `docker build -t log-processor:1.0 .`, packaging the app and its dependencies.
4. **Test** — The container is run locally with `docker run --rm -v $(pwd)/output:/app/output log-processor:1.0` and output is verified manually.
5. **Publish** — The tested branch is merged into `main` via a Pull Request and pushed to the remote repository. CI/CD automation is not implemented in this version.

#    Stash

git stash temporarily shelves your uncommitted changes and returns the working directory to a clean state, without losing any work.

git stash or git stash push -m “description”

Saves current changes and restores the working directory to the last commit.

git stash list

Shows the list of saved stashes.

git stash pop

Restores the latest stash and removes it from the list.

git stash apply

Like pop, but keeps the stash in the list (useful for applying to multiple branches).

git stash drop

Deletes a specific stash.

Use case in the project: when you are in the middle of work on feature/log-processor and need to quickly switch branches or update main, run git stash first, do the other work, come back, and run git stash pop to continue.

#    Authentication Without Exposing Secrets

Ways to connect to a remote without letting a password or key appear in documentation or code:

HTTPS + Personal Access Token: GitHub no longer accepts plain passwords; it requires a token instead. You enter the token only when prompted and never write it in any file.

SSH Key: You generate a key pair; the private key stays in ~/.ssh/ and only the public key is added to GitHub. You change the remote URL to git@github.com:username/repo.git.

Credential Helper: Using git config --global credential.helper cache keeps the credential in memory for a limited time only, not on disk.

Important rule: No token, key, or password is ever written in workflow.md, in code, or in a commit. Documentation mentions only the method (SSH or HTTPS+token), never the secret itself.

Sensitive files are added to .gitignore so they never enter the repository at all.

#    Network and System Health Check

ip addr show

Shows all network interfaces with their IP addresses and UP or DOWN status.

ip route

Displays the routing table and identifies the default gateway address.

ping -c 4 <gateway-ip>

Sends four packets to the gateway and confirms that local connectivity is working.

traceroute example.com

Traces the path of packets hop by hop to the destination and reveals where a potential failure occurs.

df -h

Shows the used and free space of each partition in a human-readable format.

free -h

Shows the amount of RAM and swap in use and identifies how much memory is actually available.

uptime

Shows how long the system has been running and the average load over the past 1, 5, and 15 minutes.

hostnamectl

Shows the hostname, distribution name and version, and a kernel summary all in one place.

cat /etc/os-release

Displays the full distribution name, version, and codename from the operating system configuration file.

uname -r

Prints the exact version of the current kernel.

