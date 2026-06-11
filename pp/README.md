# PP(Packet Processing)

## How to build PP?

Build with the command,

	make

or

	make rel

for building and releasing.


## How to run PP standalone?

PP depends on CPU cores heavily, so we use different scripts for different CPUs respectively.

Regarding H3C R4900 G3(2 * CPU 6230N inside), you could simply run the command,

	:~/malone_ft/projects/jcas/pp/pp_server$ sudo ./start.sh

For others, please check below scripts respectively, for example,

	r640.start.12vlan_16cores.sh*
	r740.start.12vlan_16cores.sh*
	r740.start.sh*

If you run PP successfully, you will find a log file `pp_server.log` under the same folder.

Normally, you could find logs as below,

    pp_server(v24.07.12)
    Port 0 Pktsin : 91682
     - ibytes Total:     808599894,  - obytes Total:     0
    Port 0 Rx Speed: 0.932287 Gbps, Port 0 Tx Speed: 0.000000 Gbps
    Port 1 Pktsin : 0
     - ibytes Total:     1968,  - obytes Total:     0
    Port 1 Rx Speed: 0.000000 Gbps, Port 1 Tx Speed: 0.000000 Gbps
    Port 2 Pktsin : 0
     - ibytes Total:     1968,  - obytes Total:     0
    Port 2 Rx Speed: 0.000000 Gbps, Port 2 Tx Speed: 0.000000 Gbps
    Port 3 Pktsin : 0
     - ibytes Total:     1968,  - obytes Total:     0
    Port 3 Rx Speed: 0.000000 Gbps, Port 3 Tx Speed: 0.000000 Gbps

    vlanID keep searching? FALSE, seen: 2 vlanIDs
    vlanID_list[0] is 1605 vlanID_list[1] is 1601 
    Ring&Pool Usage: dist_ring_usage: 0.000000% tx_ring usage: 11.369049% ebcom_pool usage: 11.369038% 

    RX Thread:
     - Ebcom pkts Total: 119236 (Ebcom eth pkts Total: 592568, Not ebcom eth pkts Total: 25)
     - Received:    91677
     - Returned:    0
     - Enqueued:    91677
     - Dropped:     0
    Distributor thread:
     - In:          91677
     - Returned:    0
     - Sent:        0
     - Dropped      0
    Worker 00 Pkts: 143. Bursts(1-8): 143 0 0 0 0 0 0 0 
    Worker 01 Pkts: 50575. Bursts(1-8): 50560 0 0 0 0 0 1 1 
    Worker 02 Pkts: 40960. Bursts(1-8): 40957 0 1 0 0 0 0 0 
     - Worker processed packets in total:     592598
     - Rx Total Dropped:     0,  - Tx Total Dropped:     0,  - Dist Total Dropped:     0
     - Assemble Total Dropped:     17
    Port 0, eth_stats.ipackets 592577, eth_stats.opackets 0, eth_stats.imissed 0, eth_stats.ierrors 0, eth_stats.oerrors 0, eth_stats.rx_nombuf 0
    Port 1, eth_stats.ipackets 6, eth_stats.opackets 0, eth_stats.imissed 0, eth_stats.ierrors 0, eth_stats.oerrors 0, eth_stats.rx_nombuf 0
    Port 2, eth_stats.ipackets 6, eth_stats.opackets 0, eth_stats.imissed 0, eth_stats.ierrors 0, eth_stats.oerrors 0, eth_stats.rx_nombuf 0
    Port 3, eth_stats.ipackets 6, eth_stats.opackets 0, eth_stats.imissed 0, eth_stats.ierrors 0, eth_stats.oerrors 0, eth_stats.rx_nombuf 0

which means PP is receiving data from DU.

## How to stop PP?

Run the command below,

	:~/malone_ft/projects/jcas/pp/pp_server$ ./stop.sh

## pp_client

pp_client is used for PP unit test.

It can be run as below,

server start cmd:

    sudo ./build/pp_server-static -l 1,3,5,7,9,11,13 --trace=.*--trace-dir=/dev/shm --trace-bufsz=500M --proc-type=primary -- -p 1

client start cmd:

    sudo ./build/pp_client-static -l 15,17 -n 4 --proc-type=secondary -- -n 0
