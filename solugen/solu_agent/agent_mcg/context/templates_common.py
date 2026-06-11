ROUTE_TEMPLATES = {
    "check_route_MO":
        # function: check route MO
        """
            pr Transport=1,Router=
            lpr Transport=1,Router=
        """,
    "check_interface_route_config":
        # function: check interface configuration
        # OPTIONS: routerId=OAM/LTE/Traffic/S1
        """
        ### Get OAM/S1/Traffic/LTE MO configuration details
        get Transport=1,Router=<routerId|OAM>,InterfaceIPv4=1
        get Transport=1,Router=<routerId|OAM>,InterfaceIPv4=1,AddressIPv4=1
        get Transport=1,Router=<routerId|OAM>,RouteTableIPv4Static=1,Dst=default,NextHop=1
        ### Get VLAN port encapsulated by <routerId|OAM> interface
        get Transport=1,Router=<routerId|OAM>,InterfaceIPv4=1 encapsulation
        ### Get <routerId|OAM> interface IP address and next hop IP
        get Transport=1,Router=<routerId|OAM>,InterfaceIPv4=1,AddressIPv4=1 address
        get Transport=1,Router=<routerId|OAM>,RouteTableIPv4Static=1,Dst=default,NextHop=1 address
        ### Get VLAN port isTagged and vlanId
        get VlanPort=<routerId|OAM>
        get VlanPort=<routerId|OAM> isTagged|vlanId
        ### Get TN port encapsulated by VLAN port
        get VlanPort=<routerId|OAM> encapsulation
        """,
    "modify_interface_info":
        # function: modify interface configuration
        """
            set Transport=1,Router=<routerId|OAM>,InterfaceIPv4=1,AddressIPv4=1 address <ip/netmask|10.164.219.135/25>
            set Transport=1,Router=<routerId|OAM>,RouteTableIPv4Static=1,Dst=default,NextHop=1 <nexthopip|10.164.219.1>
        """,
    "modify_interface_vlan":
        # function: modify interface vlan configuration
        """
            set VlanPort=<vlanPort|OAM> isTagged <true|false>
            set VlanPort=<vlanPort|OAM> vlanId <vlanid|1001>
        """,           
}

UP_OPERATE_TEMPLATES = {
    "upgrade_package":
        """
        func upgrade_package
            confb+
            /labonly/rcs/disable-max-up-check
            ### Step 1: Create upgrade package
            acc SystemFunctions=1,SwM=1 createupgradepackage
            <$sftp_uri|sftp://eeeeeee@10.163.175.3/exthome/ejiomaa/CXP2020666_2-R43A152>
            <$password|123456>
            
            ### Step 2: Check UP creation status
            lt all
            pr package
            
            ### Step 3: Prepare upgrade package
            acc SwM=1,UpgradePackage=<$up_name|CXP2020666_2-R43A152> prepare
            wait 30
            polu
            
            ### Step 4: Check preparation status
            for 10
                get SwM=1,UpgradePackage=$up_name state > $state
                if $state ~ PREPARE_COMPLETED
                    break
                fi
                wait 10
            done
            
            ### Step 5: Activate upgrade package
            acc SwM=1,UpgradePackage=$up_name activate
            0  #0:hW; 1:SW
            0
            polu
            
            ### Step 6: Check activation status
            for 10
                get SwM=1,UpgradePackage=$up_name state > $state
                if $state ~ COMMIT_COMPLETED
                    break
                fi
                wait 10
            done
        endfunc
            
        """,
        "modify_up_uri_passwd":
        # Set UP uri and password
        """
            set SwM=1,UpgradePackage=$up_name uri $sftp_uri
            set SwM=1,UpgradePackage=$up_name password cleartext=true,password=$password
        """,
        "remove_up":
        """
            acc SystemFunctions=1,SwM=1 removeUpgradePackage
            <$upName|SwM=1,UpgradePackage=CXP2020666/2-R42C54>
        """,
        "disable_max_up_check":
        """
            /labonly/rcs/disable-max-up-check
        """,
}

CV_OPERATE_TEMPLATES = {
    "check_Current_cv_status": 
        # function: check Current cv state or status
        """
            cvcu
            cvls
        """,
     "switch_cv": 
        # function: switch to one CV saved before
        """
            cvre <cvName>
            y
        """, 
    "delete_cv": 
        # function: delete one CV saved before
        """
            cvrm <cvName>
            y
        """,
    "save_cv": 
        # function: save current configuration to CV
        """
            cvms <cvName>
        """,
}


UPGRADE_PROCEDURES = {
    "5.2 Software Upgrade ECIM/COM": """
        Software Upgrade procedure for ECIM/COM nodes
        
        Step 1: Delete old UpgradePackage if necessary to free up disk space
        del upgradepackage=<oldpackage>
        
        Step 2: Create the UpgradePackage MO
        acc swm=1 createupgradepackage
        - At the first prompt, enter the URI from where to fetch the package, eg: sftp://<username>@<ipaddress>/<path>
        - At the next prompt, enter the server password
        
        Step 3: Perform the SW installation
        acc upgradepackage=<name>$ prepare
        
        Step 4: Monitor installation progress
        polu
        
        Step 5: Perform the SW upgrade
        acc upgradepackage=<name>$ activate
        
        Step 6: Monitor upgrade progress (confirmUpgrade will be done automatically)
        polu
        
        Step 7: Check that the new cv is using the new upgrade package
        cvls
        
        Note: If polu was not run after performing rebootnodeupgrade, the upgrade will have to be manually confirmed:
        • get upgradepackage=<name>$ state -> wait until state "awaitingconfirmation"
        • acc upgradepackage=<name>$ confirm
        
        Example workflow:
        # Delete old package
        del upgradepackage=CXP9024418_6_R55A123
        
        # Create new upgrade package
        acc swm=1 createupgradepackage
        # Enter: sftp://user@10.20.30.40/software/CXP9024418_6_R56A456.zip
        # Enter password when prompted
        
        # Prepare (install) the package
        acc upgradepackage=CXP9024418_6_R56A456$ prepare
        
        # Monitor preparation
        polu
        
        # Activate (upgrade) the package
        acc upgradepackage=CXP9024418_6_R56A456$ activate
        
        # Monitor activation
        polu
        
        # Verify new configuration version
        cvls
        """,
}



CAPTURE_BB_TRACE = {
   "capture_BB_trace_background_method1":
      # function: For medium and high-intensity traces capture bb traces | 中高强度抓取BB trace
      """
      ### Step 1: Kill existing traces and close monitor
      mtd kill -all
      monuk-

      ### Step 2: Bury trace objects, examples as following
      bbte @N_R4_0 log enable * ULL1COMMONNR.29
      mtd @N_R4_0 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_clearTdrStats() -dest RTS_WAIT

      ### Step 3: Start monitor (updates $capcommand)
      monu all

      ### Step 4: Extract command prefix before -f
      $trace_cmd = $capcommand -s  -f.*

      ### Step 5: confirmation before capturing trace
      $confirm = readinput(请输入 y 确认开始抓取: )
      if $confirm !~ ^y
         print "❌ 用户取消操作，未执行 trace 抓取"
         return
      fi
    
      print "✅ 用户已确认，开始抓取 trace..."

      ### Step 6: capture command, for instance as following: capture trace for 20 seconds
      $output_file = test.pcap
      $trace_cmd_full = $trace_cmd -f $output_file -d 20s 
      
      ### Step 6: capture traces in background
      bg l $trace_cmd_full
      
      ### Step 7: check capturing status in background
      bgs
      bgw
      """,
    "capture_BB_trace_background_method2":
      # function: For medium and high-intensity traces capture bb traces | 中高强度抓取BB trace
      """
      ### Step 1: Kill existing traces and close monitor
      mtd kill -all
      monuk-

      ### Step 2: Bury trace objects, examples as following
      bbte @N_R4_0 log enable * ULL1COMMONNR.29
      mtd @N_R4_0 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_clearTdrStats() -dest RTS_WAIT

      ### Step 3: Start monitor (updates $capcommand)
      monu all

      ### Step 4: confirmation before capturing trace
      $confirm = readinput(请输入 y 确认开始抓取: )
      if $confirm !~ ^y
         print "❌ 用户取消操作，未执行 trace 抓取"
         return
      fi
    
      print "✅ 用户已确认，开始抓取 trace..."

      ### Step 5: Extract command prefix before -f
      $trace_cmd = $moncommand

      ### Step 6: capture command, for instance as following: capture trace for 20 seconds
      $output_file = test.pcap
      $trace_cmd_full = $trace_cmd > $output_file &
      
      ### Step 7: capture traces in foreground
      l $trace_cmd_full
      
      ### Step 8: Wait for trace collection
        wait <duration>

      ### Step 9: Kill background process using auto-stored PID
        l kill -9 $background_pid
      """,
   "capture_BB_trace_foreground_method1":
      # function: For low-intensity traces, semi real-time viewer to console can be used capture bb traces | 低强度抓取BB trace
      """
      ### Step 1: Kill existing traces and close monitor
      mtd kill -all
      monuk-

      ### Step 2: Bury trace objects, examples as following
      bbte @N_R4_0 log enable * ULL1COMMONNR.29
      mtd @N_R4_0 debug -target draUlNrMdbfCeIfC -fun DRAULNRMDBFCE_XBMACTOR_clearTdrStats() -dest RTS_WAIT

      ### Step 3: Start monitor (updates $capcommand)
      monu all

      ### Step 4: Extract command prefix before -f
      $trace_cmd = $moncommand

      ### Step 5: capture command, for instance as following: capture trace for 20 seconds
      $output_file = test.pcap
      $trace_cmd_full = $trace_cmd > $output_file
      
      ### Step 6: capture traces in foreground
      l $trace_cmd_full
      """,
   "check_NR_trace_buried":
      """
      bbte @N_R4_0 log status -p
      """,
   "check_LTE_trace_buried":
      """
      bbte @LRAT log status -p
      """,
   "delete_NR_trace_buried":
      """
      bbte @N_R4_0 log reset
      """,
   "delete_LTE_trace_buried":
      """
      bbte @LRAT log reset
      """,
   "capture_command_syntax":
      # Capture command reference - TraceCapture tool for EMCA traces
      """
      ### Basic Usage:
      capture -r <router-ip> -f <output.pcap>
      
      ### Common Options:
      -f, --file <file>           Output file (mandatory)
      -r, --router <ip>           Router address (default: localhost)
      -m, --monitor <ip1,ip2>     Address filter list (comma-separated)
      -s, --size <size>           Rotate when file reaches size (e.g., 50M, 100G)
      -R, --rotate <count>        Keep max <count> files, delete oldest
      -d, --duration <time>       Run for duration (e.g., 10s, 2m, 1h)
      -v, --verbose               Verbose mode with capture status
      -T, --traceTypes <types>    Filter trace types: cpp,hicap,event,nrcelltrace,nruetrace,rtt
      --traceStatistic <file>     Generate EMCA trace statistics
      
      ### Port Options:
      -t, --te <port>             CPP T&E traces (default: 33078, -1 to disable)
      -H, --hicap <port>          HiCap traces (default: 33079, -1 to disable)
      -E, --event <port>          Event traces (default: 51543, -1 to disable)
      --nr-celltrace <port>       NR Cell Trace (default: 51544, -1 to disable)
      --nr-uetrace <port>         NR UE Trace (default: 51545, -1 to disable)
      -RT, --rttstream <port>     RTT stream (default: 33077, -1 to disable)
      
      ### Examples:
      # Basic capture
      capture -r 10.163.201.178 -f trace.pcap
      
      # Rotating logs: 50MB files, keep 10 files max
      capture -r 10.163.201.178 -f trace.pcap -s 50M -R 10 -v
      
      # Filter by monitor address and duration
      capture -r 10.163.201.178 -m 10.163.226.71 -f trace.pcap -d 5m
      
      # With statistics output
      capture -r 10.163.201.178 -f trace.pcap --traceStatistic stats.txt -v
      """,
   "bbte_log_command_syntax":
      # bbte log command - Base band trace & error management
      """
      ### Description:
      Handles toggling trace points, trace objects and profiles.
      Allows the current state to be printed and saved.
      
      ### Syntax:
      bbte [@<XBM>] log <subcommand> [options]
      
      ### Subcommands:
      
      # List all connected trace agents
      [listagents | la] [-v]
      
      # Print enabled traces and profiles
      log status [<program>] [-p]
          -p: Show activated profiles and manually set traces
      
      # Save trace configuration (survives restarts)
      log save <program> [-s <survive cycles>]
          -s: Survive cycles [0-15], default=1, 0=remove config
      
      # Enable trace object/point/profile
      log enable <program> <name> [-v] [-c] [--lttng <log level>]
      log enable <program> <prefix> <suffixes> [-v] [-c] [--lttng <log level>]
      
      # Disable trace object/point/profile
      log disable <program> <name> [-v] [-c] [--lttng <log level>]
      log disable <program> <prefix> <suffixes> [-v] [-c] [--lttng <log level>]
      
      # Reset traces to default
      log reset <program> [<name>]
      log reset <program> [<prefix> <suffixes>]
      
      # Read/stream/clear trace logs
      log read <program>        # Print trace for one agent
      log stream <program>      # Continuously stream traces
      log clear <program>       # Clear trace log
      
      # Configure grant and threshold
      log setgrant <program> <grant> <threshold>
      
      # Set/reset log stream ID
      log setstreamid <program> <stream id>
      log resetstreamid <program>
      
      ### Parameters:
      <program>       EMCA name like EMCA1 or EMCA1/VM0 (get from 'bbps' command)
      <name>          Trace object/point/profile name (e.g., CommonTestObj1, utracePoint, myProfile)
      <prefix>        Name prefix (dot automatically inserted)
      <suffixes>      Space-separated suffixes
      <grant>         Number of grants for trace agent
      <threshold>     Threshold value for log indication
      
      ### Options:
      -v, --verbose   Print warnings about traces that couldn't be activated
      -c, --crash     Configure trace to crash EMCA when emitted
      --lttng         Send trace to lttng log with specified level:
                      TRACE_ERR, TRACE_WARNING, TRACE_INFO, TRACE_DEBUG_SYSTEM
      -s <cycles>     Survive cycles for saved config [0-15]
      -p              Show profiles and manually set traces
      @<XBM>          Specify XBM (e.g., @LRAT, @N_R4_0)
      
      ### Valid Trace Object Groups:
      check, error, enter, return, info, trace1-9, state_change,
      bus_send, bus_receive, req_sig, send_sig, param, interface, trace_obj
      
      ### Examples:
      # Enable single trace point on all EMCAs
      bbte log enable * uTracePoint.1
      
      # Enable multiple trace points using prefix/suffix
      bbte log enable * uTracePoint 1 2
      
      # Enable trace object groups
      bbte log enable * myTraceObj info error
      
      # Enable with XBM specification
      bbte @N_R4_0 log enable * ULL1COMMONNR.29
      bbte @LRAT log enable EMCA1 myProfile
      
      # Check status with profiles
      bbte @N_R4_0 log status -p
      bbte @LRAT log status EMCA1 -p
      
      # Save configuration for 5 restart cycles
      bbte log save EMCA1 -s 5
      
      # Reset all traces
      bbte @N_R4_0 log reset *
      bbte @LRAT log reset EMCA1
      
      # Stream traces in real-time
      bbte log stream EMCA1
      
      # Configure with lttng logging
      bbte log enable EMCA1 myTrace --lttng TRACE_WARNING
      """
}


CAPTURE_L3_TRACE = {
    "capture_L3_trace":
        # capture L3 trace | 抓取/读取L3 trace
        """
        ### Step 1: Close monitor
        mon-
        
        ### Step 2: Enable/Bury L3 Trace Objects
        # Bury trace objects here, example as following
        te e * com_ericsson_rc_ue_nr_endc
        te e * com_ericsson_rc_cell_nr
        te save *
        
        ### Step 3: Start monitor and get capture command
        mon+
        # The monitor client command is printed on screen and stored in $moncommand
        
        ### Step 4: Capture log
        # Method 1: Run in foreground
        l $moncommand
        
        # Method 2: Run in foreground with output redirection
        l $moncommand > $logdir/l3_log.raw
        
        # Method 3: Run in background (useful for scripts)
        l $moncommand > $logdir/l3_log.raw &
        # Wait for trace collection
        wait <duration>
        # Kill background process using auto-stored PID
        l kill -9 $background_pid
        """,
}

CAPTURE_DU_TELOG_TRACE = {
    "capture_telog_trace":
        # capture DU/BB te log | 抓取/读取DU/BB re log
        """
        ### Step 1: Clear historical logs
        te log clear
        
        ### Step 2: Bury L3 trace objects (mandatory step)
        # Bury trace objects here, example as following
        te e * com_ericsson_rc_ue_nr_endc
        te e * com_ericsson_rc_cell_nr
        te save *
        
        ### Step 3: Capture log to file
        l+ /home/sa/sa/telog.txt
        # Perform operations here
        # After operations complete, read and close log
        te log read
        l-
        """,
}


PM_EVENTJOB_TEMPLATES = {
    "check_eventjob":
        # function: check EventJob MO and verify event existence
        # EventProducer: CUCP/CUUP/DU/Lrat, EventJob ID: 10000~10005
        # LTE events (INTERNAL_PER_CELL_*/INTERNAL_PROC_*) → Lrat
        # NR events (DuPer*/DuProc*) → DU/CUCP/CUUP
        """
        ### Check all EventJob MOs
        lpr EventJob

        ### Verify event exists
        emom ctr <eventKeyword|INTERNAL_PER_CELL_DUCT>

        ### Check specific EventJob status
        pgets <producer|Lrat>,EventJob=<jobId|10005>
        """,
    "configure_eventjob":
        # function: configure EventJob (pause → set filter → activate)
        # NOTE: pset is OVERWRITE operation, include all desired events separated by |
        # pcrp/pcr cannot create EventJob, only PmJob for counters
        # MO path: SystemFunctions=1,PmEventM=1,EventProducer=<X>,EventJob=<id>
        """
        ### Step 1: Check current status
        pgets <producer|Lrat>,EventJob=<jobId|10005>

        ### Step 2: Pause EventJob (mandatory before modification)
        pbl <producer|Lrat>,EventJob=<jobId|10005>

        ### Step 3: Set event filter (OVERWRITES all existing events)
        # Single event:
        pset <producer|Lrat>,EventJob=<jobId|10005> <eventName|INTERNAL_PER_CELL_DUCT_INTERFERENCE_REPORT>
        # Multiple events (use | separator):
        # pset <producer|Lrat>,EventJob=<jobId|10005> EVENT1|EVENT2|EVENT3

        ### Step 4: Activate EventJob
        pdeb <producer|Lrat>,EventJob=<jobId|10005>

        ### Step 5: Verify configuration
        pgets <producer|Lrat>,EventJob=<jobId|10005>
        """,
}


PM_EVENT_COMMANDS = {
    "check_eventjob_status":
        # function: check EventJob status and event content
        """
        ### Check all scanner/EventJob status
        pst

        ### Check specific EventJob details
        pgets <producer|Lrat>,EventJob=<jobId|10005>

        ### Check full MO attributes
        get SystemFunctions=1,PmEventM=1,EventProducer=<producer|Lrat>,EventJob=<jobId|10005>

        ### List all EventJob MO paths
        lpr EventJob
        """,
    "check_available_events":
        # function: list available celltrace/uetrace events
        """
        ### List all celltrace events
        emom ctr

        ### Filter by keyword
        emom ctr <keyword|DUCT>

        ### List all uetrace events
        emom uetr
        """,
    "download_event_files":
        # function: download PM event files (pmef)
        # NOTE: -s/-e use UTC time, not local time
        # Local path: ~/moshell_logfiles/logs_moshell/pmfiles/<nodeIP>/ctr/
        # ROP period: default 15 min, need to wait one ROP after activation
        """
        ### Download recent 15 minutes
        pmef

        ### Download recent 1 hour
        pmef -m 1

        ### Download recent 4 hours
        pmef -m 4

        ### Download by UTC time range
        pmef -s <startTime|20260526.0145> -e <endTime|20260526.0230>
        """,
    "download_and_decode_event_files":
        # function: download and decode PM event files (pmefd)
        # Requires ltng-decoder
        """
        ### Download + decode recent 15 minutes
        pmefd

        ### Download + decode recent 1 hour
        pmefd -m 1

        ### Download + decode recent 4 hours
        pmefd -m 4

        ### Download + decode by UTC time range
        pmefd -s <startTime|20260526.0145> -e <endTime|20260526.0230>

        ### CellTrace only
        pmefdc

        ### UeTrace only
        pmefdu
        """,
    "view_decoded_files":
        # function: view decoded event files
        """
        ### View decoded file
        l cat <decodedFilePath>.dec

        ### Grep keyword in decoded file
        l cat <decodedFilePath>.dec | grep -i <keyword>
        """,
    "view_node_rop_files":
        # function: view ROP directory on node
        """
        ### View ROP directory (PM counter XML)
        ftree /rop
        """,
    "clean_local_event_files":
        # function: clean local downloaded event files
        """
        ! rm -rf ~/moshell_logfiles/logs_moshell/pmfiles/<nodeIP>/ctr/
        """,
}
