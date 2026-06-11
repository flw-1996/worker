# record & replay

# This is Realbox record based on DPDK23.11

' If you got below error, please run ./script/setup.sh in vendor repo first
> /usr/bin/ld: cannot find -lmtcr_ul: No such file or directory

## How to install prerequisites?

    ./install.sh

## How to run record?

	Usage: sudo ./record.sh <scenario name>

	For example,

	sudo ./record.sh 3ports_together


Normally, you will find files keeping increasing as below,

    xe@xe:~/tools/record$ ll -r
	-rw-r--r--  1 root    root     60G Nov  4 03:23 2024-11-04-02-57-40_3ports_together_port2.pcapng
	-rw-r--r--  1 root    root     51G Nov  4 03:23 2024-11-04-02-57-40_3ports_together_port1.pcapng
	-rw-r--r--  1 root    root     53G Nov  4 03:23 2024-11-04-02-57-40_3ports_together_port0.pcapng
	-rw-r--r--  1 root    root    3.2M Nov  4 03:24 2024-11-04-02-57-40_3ports_together.log

Which means record is working.

When you plan to finish record, execute stop.sh as below,

	xe@xe:~/tools/record$ ./stop.sh
	Found process with ID: 125114
	Closed realbox_rec with SIGINT

## How to record 3 pcapng(s) on the same disk?

Update `./record.sh`, and add `-s` on the command line,

	sudo ./build/$JCAS_RECORD_NAME -l 1,3,5,7,9,11,13 --log-level user1,debug --trace="mln.ether.mac.addr.fp" --trace-dir=. --trace-bufsz=1024M -- -p 7 -s -e $pcapng_name > $log_name 2>&1 &

## How to record 3 pcapng(s) on the different disks?

Update `./record.sh`, and remove `-s` on the command line,

	sudo ./build/$JCAS_RECORD_NAME -l 1,3,5,7,9,11,13 --log-level user1,debug --trace="mln.ether.mac.addr.fp" --trace-dir=. --trace-bufsz=1024M -- -p 7 -e $pcapng_name > $log_name 2>&1 &

## How to run replay?

Normally, put the JCAS data under /ssd0/ebiazha/realbox_data. For example,

	/ssd0/realbox_data$ tree
	├── f64
	│   ├── Case105_A_B_CXP2010174_98-P7011_240724.log
	│   ├── Case105_A_B_CXP2010174_98-P7011_240724.pcapng
	│   ├── Case106_A_B_CXP2010174_98-P7011_240724.log
	│   ├── Case106_A_B_CXP2010174_98-P7011_240724.pcapng
	│   ├── Case107_A_B_CXP2010174_98-P7011_240724.log
	│   ├── Case107_A_B_CXP2010174_98-P7011_240724.pcapng
	│   ├── Case109_A_B_CXP2010174_98-P7011_240724.log
	│   ├── Case109_A_B_CXP2010174_98-P7011_240724.pcapng
	│   ├── Case10_A_B_CXP2010174_98-P7011_240725.log
	│   ├── Case10_A_B_CXP2010174_98-P7011_240725.pcapng
	│   ├── Case12_CXP2010174_98-P7011_240725.log
	│   ├── Case12_CXP2010174_98-P7011_240725.pcapng
	│   ├── Case8_A_B_CXP2010174_98-P7011_240724.log
	│   └── Case8_A_B_CXP2010174_98-P7011_240724.pcapng

Then you could run replay with one of the below commands,

	./replay.sh ens1f0np0 /ssd0/realbox_data/f64/Case105_A_B_CXP2010174_98-P7011_240724.pcapng           <== Run replay once.

	./replay.forever.sh ens1f0np0 /ssd0/realbox_data/f64/Case105_A_B_CXP2010174_98-P7011_240724.pcapng   <== Run replay forever.

Notice that you probably need to replace `ens1f0np0` with the real interface that you are using.

If you want to stop it, just run below commands as you needed.

	./stop.sh record   <== stop record only
	./stop.sh replay   <== stop replay only
	./stop.sh          <== stop replay all

# Issues

## Permission denied

When you encounter a "Permission denied" error in Ubuntu while trying to read a .pcapng file with tcpdump, even though the file permissions are set to 777, it's likely due to one of the following reasons:

AppArmor Restrictions:

Ubuntu uses AppArmor, a security module that can restrict the actions of programs. If tcpdump is confined by an AppArmor profile, it might not have the necessary permissions to access files in certain locations, regardless of the file's permissions.
To check if AppArmor is affecting tcpdump, you can temporarily set the profile to complain mode, which logs denied actions but does not enforce them:
Copy code
sudo aa-complain /usr/sbin/tcpdump
If this resolves the issue, you may need to adjust the AppArmor profile for tcpdump.
