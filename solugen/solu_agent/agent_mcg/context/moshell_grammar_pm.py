"""Moshell Grammar Dictionary Format"""


PM_MOSHELL_CMD_SYNTAX = {
    "4.4.1 pmom - Print PM counter descriptions":
        """
        pmom[acdpo] [<moclass>] [<counter>] [<data-type>] [<flags>] [<description>]
        Supported interfaces: CPP, ECIM, YANG
        
        Options: a=show attributes, c=show children classes, d=no description, p=platform MOs, o=application MOs
        Flags: deprecated, notInMOM, notImplemented, ropReset, noReset, PEG, GAUGE, PDF, CC, DER
        
        Examples:
        pmom atmp                       # List all PM counters for AtmPort MO
        pmom atmp cell                  # View AtmPort counters matching "cell"
        pmom atmp .                     # View description of all AtmPort counters
        pmomd . reject                  # List all counters matching "reject"
        pmomd . . . . reject            # List all counters whose description contains "reject"
        pmomd . . sequence:long         # List counters of type sequence:long
        pmomd . . . peg                 # List all PEG type counters
        pmomd . . . noreset             # List counters not reset at ROP boundary
        """,

    "4.4.2 kmom - Print KPI descriptions and formulas":
        """
        kmom[d] [<area>] [<kpiname>] [<MOclass>] [<formula>] [<kpidescription>]
        Supported interfaces: CPP, ECIM, YANG
        
        Options: d=shorter printout without description and formula
        
        Examples:
        kmomd access                    # List all accessibility KPIs
        kmomd . sp                      # List KPIs matching "sp"
        kmomd . . utrancell             # List KPIs on UtranCell MO class
        kmomd . . . pmTotNoRrcConnectReqCsSucc  # List KPIs containing this counter in formula
        kmomd . . . . multi             # List KPIs containing "multi" in description
        kmom . sp_a                     # Show description and formula for KPI Sp_A
        """,

    "4.4.3 pget/lpget - Read PM attributes from MOs":
        """
        pget[m]/lpget[m] [<moGroup>|<moFilter>|<proxy(s)>|all] [<attribute-filter>|all] [<value-filter>]
        Supported interfaces: CPP, ECIM
        
        Options: m=read via MibManager (CPP only)
        Exception values: -1=all faulty, -2=particular faulty, -3 to -13=detailed exceptions
        Limitations: Not supported offline or for RNC application MOs
        
        Examples:
        pget vcltp                      # Read all PM attributes from VclTp MOs
        pget atmport received           # Read "received" counters from AtmPort
        """,

    "4.4.4 spget/lspget - Read PM attributes one by one":
        """
        spget/lspget [<moGroup>|<moFilter>|<proxy(s)>|all] [<attribute-filter>|all] [<value-filter>]
        Supported interfaces: CPP, ECIM
        
        Slow but useful when standard pget fails due to attribute exception
        """,

    "4.4.5 hpget/lhpget - Read PM attributes horizontally":
        """
        hpget[c][m]/lhpget[c][m] <moGroup>|<moFilter>|<proxy(s)> [<attribute-filter>] [<value-filters>...]
        Supported interfaces: CPP, ECIM
        
        Options: c=CSV format, m=single table for all MOs
        
        Examples:
        hpget vcltp                     # Print counter values horizontally
        hpget vcltp . ^0$ !^0$          # Show vcltps with 0 receivedCells and >0 transmittedCells
        """,

    "4.4.6 pdiff/lpdiff - Print PM counter incrementation":
        """
        pdiff/lpdiff [<moGroup>|<moFilter>|<proxy(s)>|all] [<attribute-filter>|all] [<value-filter>]
        Supported interfaces: CPP, ECIM
        
        Runs two pget commands separated by pm_wait interval (default 25s), shows incrementation
        Results stored in MO group "pdiff_group"
        
        Examples:
        pdiff vcltp transmit !^0        # Check VclTp with transmittedcells incremented
        pdiff pdiff_group receive ^0    # Check if receivedcells not incremented
        pdiff os155 es !^0              # Check Os155SpiTtp with errored seconds incremented
        acc pdiff_group eteloopback     # Perform loopback test on pdiff_group MOs
        """,

    "4.4.7 hpdiff/lhpdiff - Print PM incrementation horizontally":
        """
        hpdiff[m]/lhpdiff[m] [<moGroup>|<moFilter>|<proxy(s)>|all] [<attribute-filter>|all] [<value-filters>...]
        Supported interfaces: CPP, ECIM
        
        Options: m=single table for all MOs
        
        Examples:
        hpdiff vcltp transmit|receiv    # Print counter increments horizontally
        hpdiff vcltp transmit|receiv ^0$ !^0$  # Show vcltps with 0 received and >0 transmitted
        """,

    "4.4.8 pmx - Display counter/KPI values from ROP files or real-time":
        """
        pmx[hfdnsckwlb3zeityjp89] [<mofilter>|<mogroup>] [<counter-filter>|<kpi(s)>] [-z <mogroup>] [-l <zipfile>|<directory>] 
        [-w <webdirectory>] [-m <minushours>] [-p <plushours>] [-s <startdate>[.<starttime>]] [-e <enddate>[.<endtime>]] 
        [-a|-d|-h|-u] [-o <outputFormat>] [-tz <hrs>] [-f <formulafile>] [-j <precision>] [-mo <regexp>] [| <unix-cmds>]
        
        Display counter or KPI values, extracted from the statistics ROP files, or from the MOs in real-time.
        Supported interfaces: CPP, ECIM, YANG
        
        Arguments:
        • First argument (mofilter/mogroup): Specify MO instances whose counters shall be printed
          - Can be identified by an MO group or by a regular expression matching the LDN of the MOs
          - Use exclamation mark (!) to print all MOs except those matching the filter
        • Second argument: Either
          - A regular expression matching the name(s) of the counter(s) that shall be printed (e.g., rrc.*success)
          - A regular expression matching the name(s) of the KPI(s) that shall be printed (e.g., rrc.*success)
            KPI formulas are read from the default formula file in moshell/commonjars/pm or from the formula file specified in "-f" option
        • If both arguments are omitted, the XML ROP files are parsed and the result is stored on file instead of being displayed to screen
          Result files will be stored in ~/moshell_logfiles/logs_moshell/pmfiles/nodeipaddress (can be changed with pm_logdir variable)
        
        Options:
        e  : Display KPI values instead of counter values. KPI formulas taken from default or specified formula file (-f option)
        t  : Print real-time counter/KPI values from "pget". Not applicable for RNC radio network KPIs
        td : Print real-time counter/KPI values from "pdiff". Not applicable for RNC radio network KPIs
        y  : Print KPI values from the ropfiles in the kpiDataPath (/c/kpi_data). Only applicable to CPP nodes that support PmKpi definitions
        h  : Display the counters side-by-side (h as in horizontal). Otherwise, there is one line for each MO instance and counter
        f  : Prevent pmx from rechecking if there are any newer xml files (f as in fast)
        d  : Needed for parsing PEG counters which are not reset at the end of each ROP period. In pmom command, these counters are marked with the tag PEG,noReset. The command pmomd . . . peg,noreset will show all such counters
        dd : Same as d but allows negative delta values
        n  : Aggregate all counters on MO level
        k  : Keep the counters marked with the suspected faulty tag <sf>TRUE</sf>, without this option they are discarded
        s  : Flag the counters with negative or empty value, or those marked with the suspected faulty tag <sf>TRUE</sf>. The counters are then displayed with a label showing SuspectedFaulty, NegativeCounter, or, EmptyCounter
        c  : Display the number of counter instances in the ROP file. Should be identical to the number of active counter instances shown in pgetsn
        3  : Print 3GSIM instantaneous counters from /c/3gsim/stats
        i  : Print ETIPG counters from CELLO_IPTRAN_DEBUG_LOG
        j  : Print the raw pmextract output without cross-tabulation
        w  : Generate a web report in table and graph format. The -w switch can be used to specify the location of the webpage. Currently works best with Firefox. The generated html files cannot be opened locally but must be uploaded to a web server and viewed via a URL
        z  : Print the timestamps in the timezone of the workstation where moshell is executing
        9  : Parse the ENM ropfiles (eg EBS) instead of the ropfiles that were collected from the node. Works toward a node connected with AMOS or in offline mode connected to dcgm collected with AMOS
        l  : Generate an excel graph. If the graph shall compare two different periods, specify the periods with the options: -s1 <startperiod1> -e1 <endperiod1> -s2 <startperiod2> -e2 <endperiod2>
        l8 : Generate an excel graph for PDF counters based on time. The list of such counters can be found with command "pmom . . sequence . seconds". Example: pmCabinetTemperature, pmCabinetFanSpeed, pmPowerConsumption, etc
        lb : For treating buckets in PDF counters as separate counters
        lp : Generate an excel graph where the PRB values on the X-axis (instead of time). Example: pmxelp sectorcarrier= prb -> will include all PRBs on the SectorCarriers. Example: pmxelp ,sectorcarrier= prb([0-9]|[1-4][0-9]|50)$ -> Plot the first 50 PRBs on the LTE SectorCarriers
        
        Switches:
        -m, -p, -s, -e : For specifying a time span, see h pmr (Section 4.4.10) for more information. By default, the time span will only cover the latest ROP file (equivalent to -m 0.25)
        -a, -d, -h, -u : For specifying if any time aggregation should be used. Time aggregation can be done on hour basis ("-h"), day basis ("-d") or on the whole timespan ("-a"). If the switch is not included, then no time aggregation will occur but the timestamps will be shown to the minute. If timestamps should be shown per second (e.g. in case of ROP shorter than a minute) then the "-u" option can be used
        -z <mogroup>   : To save the MOs listed in the printout to a MO group
        -l <file>|<dir>: For specifying a directory containing ROP files. In this case, pmx will parse the ROP files stored in that directory instead of from the node. Can also be used in offline mode. To parse the ENM ropfiles located in a dcgm, the variable $enmfiles.zip can be used to point to the path of the ENM ropfiles. Eg: -l $enmfiles.zip
        -o <fmt>       : For specifying the output format. By default, the output is text but it is possible to specify: csv, html, or htmltab
        -w <dir>       : For specifying the path where the web report will be stored. Only applicable with option w (pmxw). When -w is not given, a default location will be chosen for the web report
        -tz <hrs>      : For printing the timestamps a specific timezone. Eg: -tz +10 will show the timestamps in UTC+10 timezone. Note: this setting can be saved in the moshellrc uservariable tz_option
        -j <precision> : To specify the number of digits after the decimal point (eg: -j 2 => 2 digits after the decimal point). Only applicable with "pmxe"
        -mo <regexp>   : To specify a regular expression for aggregation at MO level. Eg: -mo ManagedElement=([^,]+) => aggregate at ManagedElement level. The field specified in the "-mo" option will correspond to the field specified in the "-m" option in pmXtab. More info on this field can be found in the help of pmXtab (moshell/pmXtab --help)
        -f <formulafile>: To specify a different formula file than the default one (when using "pmxe")
        
        It is possible to pipe the command into a unix command (eg: grep, sort, etc).
        
        Examples:
        pmx utrancell downtime          # All counters matching "downtime" on all MOs matching "utrancell" for the last ROP period
        pmxz utrancell downtime         # Same as above but timestamps will be displayed in the workstation local time instead of utc time
        pmx utrancell downtime -tz -5   # Same as above but timestamps will be displayed in the timezone UTC-5
        pmxh utrancell downtime         # Same as above but the counters will be displayed side-by-side
        pmxh utrancell downtime -m 3 -a # Same as above but the last 3 hours (12 ROP periods) will be read and aggregated into one value
        pmxhf utrancell downtime -m 3 -a | sort -k 2  # Print same as above without rechecking for new ROP files ("f" option), then sort on the second field ("| sort -k 2")
        pmx -m 2                        # Fetch and parse all ROP files from the last two hours, result to be stored on disk
        pmxf -s 19000101                # Parse all ROP files that currently exist in the pmlog directory in the workstation
        pmxs -m 0.25                    # Show the counters marked as suspected faulty for the last 15 minute ROP period
        pmxn !utrancell=iub-10 pmTotNoRrcConnectReq$  # Show the counter pmTotNoRrcConnectReq aggregated on all cells except cell iub-10
        pmxw utrancell=iub-10-1 pmTotNoRrcConnectReq$ -m 24  # Show the evolution in graphical format (web) over the past 24 hours of the pmTotNoRrcConnectReq counter on the MO utrancell=iub-10-1
        pmxl utrancell=iub-10-1 pmTotNoRrcConnectReq$ -m 24  # Show the evolution in graphical format (excel) over the past 24 hours of the pmTotNoRrcConnectReq counter on the MO utrancell=iub-10-1
        pmxlb utrancell=iub-10-1 pmTotNoRrcConnectReq$ -s1 20140101.0900 -e1 20140101.1000 -s2 20140101.1100 -e2 20140101.1200  # Compare the evolution of the counter pmTotNoRrcConnectReq in the period 20140101 from 9:00 to 10:00, with the period from 11:00 to 12:00, and use bucket option
        pmxi slot=24 reject             # Print the ETIPG counters from slot 24 whose name match the word reject
        pmxel utrancell drop -m 24      # Print the utrancell KPIs whose name match the word "drop" for the last 24 hours and output in excel format
        pmxen utrancell drop            # Print the utrancell KPI whose name match the word "drop" and aggregate at node level for the last 15 minutes
        pmxet fdd interferencepwr$      # Print the KPI Int_RadioRecInterferencePwr on all EUtranCellFDD
        pmxetd fdd interferencepwrprb[0-9]$  # Print the KPI Int_RadioRecInterferencePwrPrb on all EUtranCellFDD
        pmxetd giga giga                # Print the KPIs matching "giga" on all MOs matching "giga" (eg "gigabit" MOs)
        pmxetd eth eth                  # Print the KPIs matching "eth" on all MOs matching "eth" (eg "ethernetport" MOs)
        pmxetd atm atm                  # Print the KPIs matching "atm" on all MOs matching "atm" (eg "atmport" MOs)
        pmxet fdd acc_                  # Print all accessibility KPIs on all EUtranCellFDD MOs
        pmxe sctp sctp -m 4 -a -z tadek | $gawk '($3>0 && $3!="N/A")'  # Make a mogroup called "tadek" containing all SctpAssociation MOs that have PacketLossRatio>0
        pmxe EUtranCellFDD Mob_CellHoExecSuccRate -z tadek | $gawk '($3<100 && $3!="N/A") {print}'  # Make a mogroup called "tadek" containing all EUtranCellFDD MOs that have Mob_CellHoExecSuccRate<100
        pmxelp . prb                    # Produce a graph showing the UL interference per PRB
        pmxl8 . pmCabinetTemperature -m 3  # Produce a graph showing the evolution of the cabinet temperature over the last 3 hours. The pmCabinetTemperature is a PDF counter with 6 seconds granularity
        
        Note: Only counters that are included in an active performance scanner will be displayed.
        Performance scanners can be read with the pgets command and created with the pcr command or from OSS/ENM.
        In the case of RAN nodes (RNC, RXI, RBS, eNodeB), the OSSRC/ENM does not allow external tools (such as moshell) to create/delete/modify a PM scanner. Any attempt to do this will result in OSSRC/ENM reverting the change. This is a feature of OSS/ENM and applies only to RAN nodes, not MGW.
        
        Note: Handling of duplicated counter instances
        Counter instances that are defined in several PM scanners will be reported by CPP as duplicated entries in the ROP files.
        This can lead to unexpected results, such as counters with doubled values.
        Usually the pmr/pmx commands can successfully ignore the duplicated counter entries but only when all the processed ROP files have the same type of counter duplication.
        Unexpected values will occur when some of the processed ROP files have a duplication while other don't.
        Therefore it is highly recommended to make sure that none of the counters are defined in several scanners at the same time.
        The commands pgets and pmxs will show if there are any duplicated counter instances in the PM scanners.
        """,

    "4.4.9 pmx2 - Display real-time radio performance counters":
        """
        pmx2[h][f] <mo-filter> <counter-filter> [-u] [-i 0|1|2] [<time options>] [-o <outputFormat>] [| <unix-cmds>]
        
        Display real-time radio performance counter values.
        Supported interfaces: CPP, ECIM
        
        Switches:
        h : To print the counter names horizontally and timestamps vertically. Useful if a long timespan will be printed. Without "h" option the counter names are printed vertically and the timestamps horizontally
        f : To read the counter values from local cache file instead of the node, this is quicker. Without "f" option, the counter values are re-read from the radios. If the output is empty or out of date, just re-run the command without "f" once, then it should be possible to use "f" again
        
        Options:
        -u      : To display timestamps with seconds. Without "-u" the timestamps are shown by the minute. If using the "-u" option then it is recommended to combine with the "h" switch, otherwise the line can become very long
        -i 0    : To skip counters with 6-second granularity (default)
        -i 1    : To skip counters with 900-second granularity
        -i 2    : Include all granularities, both 6-second and 900-second
        
        Time options:
        -m/-p/-s/-e : Refer to "h pmx" for more info about the time options
        
        Format options:
        -o <fmt> : For specifying the output format. By default, the output is text but it is possible to specify: "csv", "html", or "htmltab"
        
        Arguments:
        • The first argument refers to the MO, usually the FieldReplaceableUnit corresponding to the radio. Put a dot sign (wildcard) to show all radios
        • The second argument refers to the counter name. Any text string can be put here but the suggested ones are powersupply|inputvoltage|antenna|txpower|rxpower|cpri|ltu in order to see the major counter categories. To see all counters a dot (wildcard) can be used instead
        
        Examples:
        pmx2 . ltu|cpri -m 300          # Print ltu and cpri counters for the last 300 hours, with timestamps on X-axis and counter names and MOs on the Y-axis
        pmx2f . ltu|cpri -m 300         # Same as above but read from cache
        pmx2f rru-4 ltu|cpri -m 300     # Same as above but only for fieldreplaceableunit=rru-4
        pmx2fh rru-4 ltu|cpri -m 300    # Same as above but with counter names on the X-axis and timestamps and MOs on the Y-axis
        pmx2fh rru-4 ltu|cpri -m 300 -u # Same as above but with timestamps in seconds instead of minutes
        pmx2fh . dbm_avg -m 1 -i 1 -u   # Print average tx/rx power values in dbm, displayed at second level with 6-second granularity, for the last 1 hour
        """,

    "4.4.10 pmr - Produce PM KPI reports from ROP files":
        """
        pmr[agfkwop3z] [-g <mofilter>|<mogroup>] [-z <mogroup>] [-r <report(s)>] [-l <zipfile>|<directory>] [-w <webdirectory>] 
        [-i <iubCellModule-file>] [-f <formulafile>] [-c <configfile>] [-m <minushours>] [-p <plushours>] 
        [-s <startdate>[.<starttime>]] [-e <enddate>[.<endtime>]] [-o <outputFormat>] [-t <thresholdfile>] [-tz <hrs>] [|<unix-cmds>]
        
        Produce PM KPI reports, based on counter values in statistics ROP files and formulas in CPI documentation.
        Supported interfaces: CPP, ECIM, YANG
        
        Report choice:
        • If the command pmrg is used then all available reports are printed
        • If the option -r is used then it is possible to specify which reports to print. Eg: pmr -r 1,3,5-10,12 -> reports 1,3,5,6,7,8,9,10,12 are printed
        • If the option f is used then the ropfiles are simply fetched and stored in a zipfile. The zipfile is called <node>_ropfile.zip and its location is <logdir>/pmfiles/<nodeaddress>/<date_time>. A different location can be specified by running: pmrf <directory>. The zipfile can then be used for offline processing with the -l option
        • Otherwise, a menu is printed, prompting the user to enter a report number, or x to exit the pmr menu
        
        Options:
        a  : For fetching all available ROP files from the node
        f  : For fetching and saving the ROP files to a zipfile, which will be called <node>_ropfiles.zip. No reports are printed. In case of CPP nodes, a file containing MO data needed for certain reports is included
        ff : Same as f but the MO data file is not included which makes the collection quicker. This option is used when collecting a DCG since MO data will already be available in the MO dump
        g  : For printing all available reports, the menu will not be shown
        k  : For keeping the counters marked with the suspected faulty tag <sf>TRUE</sf>, without this option they are discarded
        w  : For generating a web report in table and graph format. The -w switch can be used to specify the location of the webpage. Currently works best with Firefox. The generated html files cannot be opened locally but must be uploaded to a web server and viewed via a URL
        o  : For printing official KPI reports, using the KPI names of the CPI. Currently available for RNC only
        p  : For generating PNG files, using GnuPlot
        3  : For printing 3GSIM instantaneous counters from /c/3gsim/stats
        z  : For printing the timestamps in the timezone of the workstation where moshell is executing
        
        MO filtering:
        • The option -z <mogroup> can be used to save the MOs printed by a report into a MO group
          Example: to save the MOs printed by the RNC report Worst 20 cells for RRC, run pmr -r <report> -z <mogroup>
        • The option -g can be used to calculate KPIs for a smaller group of MOs instead of all. The processing time will be quicker and it is then possible to filter results on smaller groups of resources
          Example:
          - pmr -g tdmterm will show KPIs based on TdmTermGrp counters only
          - pmr -g cellmod8 will show KPIs based on counters of cells belonging to module 8 only (where cellmod8 is a MO group created with the commands ma iubmod8 iublink module=8$ and ma cellmod8 iubmod8 reserved)
        • The option -g can also be used to exclude certain MOs from the reports, by using the exclamation mark (!) as a negative filter
          Example: to exclude the MOs printed in the report Worst 20 cells for RRC, run pmr -r <report> -z worstcellsgroup, then pmr -g !worstcellsgroup
        
        Threshold file:
        To check that the KPIs are within certain criteria, a threshold file can be specified with the option -t.
        Example of threshold file and syntax explanation can be found at moshell/examples/pm_files/thresholds.txt.
        Any KPI that are outside the the criteria specified in the threshold file will be marked in red or purple, depending on the severity.
        
        Generate Web report:
        Example:
        • pmrwg : all reports will be saved to a web page in a default chosen location which is printed at the end of the pmr printout
        • pmrw -r 1-10,14 -w /home/user/public_html/RNC14 : reports 1-10 and 14 are saved to a web page located under /home/user/public_html/RNC14
        Each pmr report in the web page shows up as a table and in some cases a graph is also generated. Currently works best with Firefox, avoid IE.
        
        Generate PNG files:
        The option "p" can be used to generate PNG files, using GnuPlot.
        (** Note : you may have to do a new re-install of cygwin to get gnuplot working)
        The GnuPlot package can be installed from cygwin "select packages" window: Graphics > gnuplot
        Example:
        • pmrp -m 24
        For RNC, it is recommended to run the plot on selected cell by using MO group. Example:
        • ma myrbs iublink=1234 reservedby
        • pmrp -m 24 -g myrbs
        
        Suspected faulty counters:
        If some ROP files contain counters marked with the "suspected faulty" tag (<sf>TRUE</sf>) then they are silently discarded unless the user has given the option k (e.g. pmrk) in which case the suspected faulty counter values will be kept. To identify which counter values are marked with the suspected faulty tag, the command pmxs can be used.
        
        Online/Offline:
        1. Online:
        To use pmr online (ie when connected to a node) just skip the -l option.
        The function will check if there are any new XML files on the node, download any new XML files to the workstation as long as their timestamp is within the timespan specified by the -m/-p/-s/-e options, get some MO configuration data and print the menu.
        
        2. Offline:
        To run pmr offline, specify the location of the ROP files with the -l option. The location can be a folder or a zipfile produced by the pmrf command. Refer to the "Offline mode" chapter for more info. To parse the ENM ropfiles located in a dcgm, the variable $enmfiles.zip can be used to point to the path of the ENM ropfiles. Eg: -l $enmfiles.zip
        
        Time options:
        If the command pmra is used then all ROP files are fetched. Otherwise, the ROP files of the last hour are fetched.
        The -m and -p options are used for specifying the timespan that the reports should cover, in hours or parts of hours.
        The timespan is relative to the node's current date/time if online, and relative to the most recent file timestamp if offline.
        Example:
        • pmr -m 5 - will show statistics for the last 5 hours
        • pmr -m 5 -p 3 - will show statistics starting 5 hours ago and 3 hours from then on (ie: up to 2 hours ago)
        • pmr -m 0.25 - will show statistics for the last 15 minutes
        • pmr -m 0.5 - will show statistics for the last 30 minutes
        • pmrf -m 18 /path/to/ropfiles - fetch the ropfiles of the last 18 hours and put them in a zipfile called <node>_ropfiles.zip in the folder /path/to/ropfiles
        By default the timespan is for the last 1 hour.
        
        The -s and -e options are used for specifying an absolute timespan. The timestamp should be in the format yyyymmdd[.hhmm] Example:
        • pmr -s 20050705 -e 20050710
        • pmr -s 20050705.1000
        • pmr -s 20050705.1000 -e 20050705.1915
        
        The -tz <hrs> switch is for printing the timestamps a specific timezone. Eg: -tz +10 will show the timestamps in UTC+10 timezone. Note: this setting can be saved in the moshellrc uservariable tz_option.
        
        Piping:
        It is possible to pipe each report into some unix commands. The pipe is done at the "Your Choice" prompt, after the menu listing all the reports. Example:
        • 4 | sort -k3 -n - to view report 4 and sort it numerically on the third column
        • 5 | grep 205 to view report 5 and grep for lines matching "205"
        • 3 | sort -k4 -n -r to view report 3 and reverse sort it numerically on the fourth column
        
        Output format:
        The output format can be specified with the -o option.
        By default, the output is text but it is also possible to specify the following formats:
        • csv Comma separated
        • html HTML
        • htmltab HTML tables only (use for embedding into a web page)
        Note: HTML reports are best generated with the option "w", e.g. "pmrw". See description further up.
        
        IubCellModule file:
        This file is only needed when offline, when printing reports aggregated on Iub/Module/AtmPort/Subrack level.
        If ROP files have been collected with "pmrf" then the file is automatically included with the ROP files and will be used when parsing the ROP files offline. Otherwise, the path of the file can also be specified with the option "-i".
        This file contains the following printouts:
        get ^aal5tpvcctp= vcltpid
        get ^unisaaltp= aal5tpvcctpid
        get ^nbapcommon= unisaaltpref
        get ^iublink= rncmoduleref
        get ^utrancell= iublinkref
        get device= spmreference
        get ^ipaccesshostet= ipInterfaceMoRef
        get ^sctp= rpuid
        pr ^(ipinterface|pluginunit|atmport|vpltp|vcltp|ethernetswitchport|ethernetswitchmoduleport|internalethernetport|gigabitethernet)=
        
        Note: Handling of duplicated counter instances
        Counter instances that are defined in several PM scanners will be reported by CPP as duplicated entries in the ROP files.
        This can lead to unexpected results, such as counters with doubled values.
        Usually the pmr/pmx commands can successfully ignore the duplicated counter entries but only when all the processed ROP files have the same type of counter duplication.
        Unexpected values will occur when some of the processed ROP files have a duplication while other don't.
        Therefore it is highly recommended to make sure that none of the counters are defined in several scanners at the same time.
        The commands pgets and pmxs will show if there are any duplicated counter instances in the PM scanners.
        
        Examples:
        pmr                             # Interactive menu for last hour
        pmr -m 5                        # Last 5 hours
        pmr -m 5 -p 3                   # Starting 5 hours ago, 3 hours from then (up to 2 hours ago)
        pmr -s 20050705 -e 20050710     # Between specific dates
        pmr -s 20050705.1000            # From specific time to now
        pmr -s 20050705.1000 -e 20050705.1915  # Between specific times
        pmrg                            # Print all reports
        pmr -r 1,3,5-10,12              # Print specific reports
        pmrf -m 18 /path/to/ropfiles    # Fetch last 18 hours to zipfile
        pmrwg                           # All reports to web page
        pmrw -r 1-10,14 -w /home/user/public_html/RNC14  # Specific reports to web
        pmrp -m 24                      # Generate PNG graphs for last 24 hours
        pmr -g tdmterm                  # KPIs for TdmTermGrp counters only
        ma iubmod8 iublink module=8$    # Create MO group for module 8
        ma cellmod8 iubmod8 reserved    # Create MO group for cells in module 8
        pmr -g cellmod8                 # KPIs for cells in module 8 only
        pmr -g !worstcellsgroup         # Exclude specific MO group
        pmr -t thresholds.txt           # Check KPIs against threshold file
        4 | sort -k3 -n                 # At prompt: view report 4, sort numerically on col 3
        5 | grep 205                    # At prompt: view report 5, grep for "205"
        3 | sort -k4 -n -r              # At prompt: view report 3, reverse sort numerically on col 4
        """,

    "4.4.11 pme - Fetch/decode event ROP files":
        """
        pme[fd][cgurvxyz] [<pm_logdir|uehexcep.zip>] [-b <boardgroup>] [-f] [-m <minushours>] [-p <plushours>] 
        [-s <startdate>[.<starttime>]] [-e <enddate>[.<endtime>]] [-o <uehoptions>]
        
        Fetch/decode event ROP files (RNC/RBS/ERBS/MSRBS/YRBS).
        Supported interfaces: CPP, ECIM, YANG
        
        Main options:
        • f for fetching the ROP files
        • d for decoding/parsing the ROP files
        
        Secondary options:
        • c for CTR/CellTrace
        • u for UETR/UeTrace
        • g for GPEH. Make sure the attribute RncFunction::gpehDataLevel is set to 1 (ALL_DATA). Otherwise the GPEH ROP files will only contain header data
        • r for RNC_Exception (/pxxyy00/RNC_Exceptions) or ENB Exceptions (/c/logfiles/troubleshooting/exception) or MSRBS Exceptions (/lrat/exception)
        • v for ENB LocalEvents (/r00xx00/localevent)
        • x for RNC UEH Exception basic files (add option "z" to store them in a zipfile)
        • y for RNC UEH Exception detailed files (add option "z" to store them in a zipfile)
        Note: If none of these options are specified then all applicable ROP files are fetched/decoded.
        
        Argument:
        The argument is optional and can either be:
        • The storage folder for the ROP files (applicable for all types of ROP files)
        • Or the path of a uehExceptions.zip file, previously collected by the command pmefxyz -m 28d
        The default location is /path/to/moshell_logfiles/logs_moshell/pmfiles/<nodeip>.
        It is also possible to change the default location in the uservariable pm_logdir.
        
        Other options:
        • -b <boardgroup> : To fetch GPEH files on certain modules only, eg: pmefdg -b mod1
        • -f : To run the wcdma decoder with option "--force"
        • -o <ueh-options> : To specify various options for the parsing of RNC UEH exceptions. See below
        
        Time options:
        The "-m" and "-p" options are used for specifying the timespan that the reports should cover, in hours or parts of hours.
        Note: To specify in days, add the letter "d".
        The timespan is relative to the node's current date/time if online, and relative to the most recent file timestamp if offline.
        By default the timespan is for the last 0.25 hour (15 minutes).
        
        RNC UEH exceptions:
        There are two kind of reports: basic and detailed.
        • basic reports ("x") contain 4 fields: EC (Exception Code), CC (Cause Code), Effect (eg: call drop), and Nr (Number of Exceptions of this type that occurred in the node)
        • detailed reports ("y") contain 4 more fields in addition to the above 4: Cell (the Cell Id where the exception occurred), sUeRc/tUeRc (the source and target bearer of the UE), procedure (the procedure during which the exception occurred)
        
        The options below are specified with the "-o" option:
        • time=a/d/h : To aggregate on the whole period (a), or on daily basis (d), or on hourly basis (h). If unspecified then "a" is the default. More than one value can be given, eg "time=adh" will print all three reports (whole period, daily, and hourly). Basic reports are not applicable on hourly basis
        • fmt=c : To print the output in csv format. Unspecified will print tab-separated
        • min=<value> : To filter out UEH exceptions that occurred less than a certain number of times, eg "min=100" will only show UEH exceptions that occurred 100 times or more. Unspecified will print all UEH exceptions
        • sort=<field> : To specify the field (1,2,3,4...) on which to sort the output. Eg: "sort=4" means to sort on the 4th column
        • sum=<list of fields> : To specify the list of fields (1, 2, 3, 4...) to be included in the report. Eg: "sum=12347" means to include fields 1,2,3,4, and 7 in the report
        
        Examples:
        pmefgd -m 5                     # Fetch and decode gpeh rop files for the last 5 hours
        pmefd -m 5 -p 3                 # Fetch and decode all event rop files, starting 5 hours ago and 3 hours from then on (ie: up to 2 hours ago)
        pmedu -m 0.25                   # Decode uetr rop files for the last 15 minutes
        pmef -m 0.5                     # Fetch all event rop files for the last 30 minutes
        pmefxz -m 28d                   # Fetch all basic UEH exception files for the last 28 days
        pmefyz -m 28d                   # Fetch all detailed UEH exception files for the last 28 days
        pmefxy -m 10d                   # Fetch both basic and detailed UEH for last 10 days
        pmed -s 20050705 -e 20050710    # Decode all event rop files between the dates 20050705 and 20050710
        pmefc -s 20050705.1000          # Fetch all ctr rop files from the 20050705 at 10:00 to now
        pmefdu -s 20050705.1000 -e 20050705.1915  # Fetch and decode uetr rop files between the 20050705 at 10:00 to the 20050705 at 19:15
        pmedx -m 10d -o time=d,fmt=c,sort=3  # Print the basic report for the last 10 days printed on daily basis, in csv format, and sorted on the 3rd column
        pmedy -m 10d -o time=adh,sum=12347   # Print only the columns 1,2,3,4,7 for the detailed reports on daily, hourly, and full period basis
        pmedy -s 20200604.0000 -e 20200604.1200 -o time=h,fmt=c,sum=123  # Print detailed report in csv format on hourly basis for the first 12 hours on 20200604, aggregate on the first 3 columns
        pmedxy -m 10d -o time=a,min=100,sum=123,sort=4  # Print both basic and detailed reports for last 10 days aggregated on the whole period, including only the first 3 fields and sorting on the 4th column
        """,

    "4.4.12 pst - List PM scanners and their state":
        """
        pst [<scan-filter>|<scan-proxy>] [<scan-state>]
        Supported interfaces: CPP, ECIM, YANG
        
        Examples:
        pst                             # List all scanners
        pst . act                       # List all active scanners
        pst gpeh susp                   # List all suspended GPEH scanners
        """,

    "4.4.13 pgets - Print counters defined in scanners":
        """
        pgets[m][n][r] [<scan-filter>|<scan-proxy>] [<contents-filter>]
        
        Print the counters defined in the scanner(s).
        Supported interfaces: CPP, ECIM, YANG
        
        Without argument, all scanners/jobs are printed.
        
        For a STATS/PM scanner, we see the following:
        • A header showing the proxy number, the scanner name, the state, the granularity period in seconds and the total number of counters activated (CPP) or the number of MeasurementReaders defined (ECIM/COM)
        • The list and number of counters grouped by MoClass
        • With the option n we see the number of counter instances for each scanner (only applicable when the contents-filter is empty)
        • For each counter, some optional tags may be shown:
          - deprecated: means that the counter is obsolete and will never be stepped
          - a number in square brackets: shown on PDF counters to indicate the number of elements in the array
          - notInMOM: means that the counter is implemented in RNC SW but not specified in the MOM. Should only happen on pre-GA SW
        
        For an EVENT scanner (GPEH/UETR/CTR), we see the following:
        • A header showing the proxy number, the scanner name, the state, and the total number of events activated in the filter
        • A list of filters such as IMSI, ACCESS_CELL, CELL, etc
        • The list and number of event filters grouped by event category
        
        It is possible to use a contents-filter. If used, then only the scanners containing a string matching the filter (not case sensitive) will be displayed.
        
        Options:
        m : Groups the printout by MO and counter instead of by scanner. It shows for each counter in how many scanners they are defined and which ones
        n : Shows the number of counter instances defined in each scanner. The number of counter instances for each scanner are kept in a cache which stays for the duration of the moshell session. To refresh the cache, run pgetsn with the option r, ie pgetsnr
        r : Refresh the cache (used with option n)
        
        Examples:
        pgets                           # Show contents of all scanners/jobs
        pgets stats|pmjob               # Show contents of all statistics scanners or pmjobs
        pgets . receive                 # List all scanners whose contents matches "receive"
        pgets . atmport.*receive        # List all scanners whose contents matches "atmport.*receive"
        pgets . cell=12345              # List all whose contents match the string "cell=12345"
        pgetsn .                        # Show the number of counter instances defined in each statistics scanner
        pgetsnr .                       # Refresh cache and show counter instances
        pgetsm . load                   # For all counters matching the word load, show if they are defined in a scanner and if yes, in how many scanners and which ones
        pgetsm . utrancell              # Same as above but for all counters belonging to utrancell
        pgetsm . 2                      # Show all counters which are defined in two scanners
        """,

    "4.4.14 pcr - Create Statistics Scanner or PmJob":
        """
        pcr[pcfpdazg]/lpcr[pcfpdazg] <ScannerName|JobName> <moclass-filter>|<moinstance-filter>|<mo-group>|<counter-file> [<counter-filter>] [<granularity>]
        
        Create a Statistics Scanner or PmJob.
        Supported interfaces: CPP, ECIM, YANG
        
        Note: EVENT scanners are already created by default and shall be set with the "pset" command.
        
        The granularity field is optional:
        • On CPP nodes, it can be set to 300, 900, or 3600 seconds
        • On COM nodes, it can be set to 10, 30, 60, 300, 900, 1800, 3600, 43200, or 86400 seconds
        By default it will be set to 900 (15 minutes).
        
        Note: In RCS commercial nodes, only 900 seconds is supported. In RCS lab nodes (unsecure DUS) it may be necessary to run the following command (followed by node restart) before being able to select other granularity values: /pms/rp ecim
        
        Options:
        c   : For activating counters on all MO classes matching the filter as well as all their children/grandchildren, etc
        f   : For adding counters even if they are already included in another scanner
        g   : For creating PmJob with MeasurementReaders on PmGroup only (all counters in each MO class will be included). Applicable for COM nodes only
        p   : For creating a PREDEF scanner. By default a USERDEF scanner is created
        z   : For specifying a custom name without prefix or suffix and/or with spaces in the name (which will be represented by "@" sign)
        d[a]: For debug. The syntax of "pcrd" is: pcrd/pcrda <counter-file> where the format of the counter-file shall be as per below. The purpose of "pcrd" is to test a counter file and identify any pm counters that are not supported by the node SW. With option "a" (pcrda), it is also possible to test which regular attributes can be included in a scanner
        
        A negative filter (!) can be used on the moclass or counter filter in order to exclude certain MOs or counters. See more info about regular expressions used in the filters in Section 3.
        
        Note: For certain MO classes, the configuration attributes can be included in the scanner. The user variable include_nonpm must be set to 1.
        
        Examples:
        pcr atmport_vcltp atmport|vcltp # A new user defined scanner is created for all MOs of class AtmPort and VclTp
        pcr atmport_vcltp atmport=ms-6-1 received 300  # Only the MO instances whose RDN match "atmport=ms-6" are included. Only counters matching "received" will be activated. The granularity period will 5 minutes (300 seconds)
        lpcr vc_scanner atmport=ms-6-1,vptlp=1,.*vcltp=100  # Only the MO instances whose LDN match "atmport=ms-6-1,vptlp=1,.*vcltp=100" are included
        pcr atmport atmportgroup        # All counters for MO group atmportgroup are added to a new scanner called atmport
        pcr atmport_utrancell ~/mycounters.txt  # All counters stored in the file /mycounters.txt are added to the scanner atmport_utrancell. See format of the counter file below
        pcrc all_transport transportnetwork  # All counters for all MO classes lying under the TransportNetwork MO are added to the scanner all_transport
        pcrc all_transport_notMtp transportnetwork!mtp3  # All counters for all MO classes lying under the TransportNetwork except Mtp3 MOs are added to the scanner all_tranport_notMtp
        pcrc all_rnc_without_utranrel rncfunction!utranrelation|utrancell !rej  # All counters for all MOs lying under RncFunction except UtranRelation and UtranCell MOs and not counters matching "rej"
        pcrp myscanner atmport          # All counters in MO classes matching "atmport" are included in the scanner PREDEF.myscanner.STATS (CPP) or PREDEF_myscanner.NOOSSCONTROL (COM)
        pcrp PRIMARY ~/primarycounters.txt  # All counters stored in the file /primarycounters.txt are included in the scanner PREDEF.PRIMARY.STATS (CPP) or PREDEF_PRIMARY.NOOSSCONTROL (COM)
        pcrz my@scanner plug|ipint      # Create a scanner with name "my scanner"
        pcrf atmport_vcltp atmport|vcltp  # Force add even if counters exist in other scanner (not recommended)
        pcrd ~/mycounters.txt           # Debug mode: test counter file and identify unsupported counters
        pcrda ~/mycounters.txt          # Debug mode: test counter file including attributes
        
        Notes:
        • If certain counters are already defined in another scanner of that node, they will be automatically excluded from the new scanner in order not to have duplicate lines in the XML file. This can be bypassed by using the f option, eg: pcrf atmport_vcltp atmport|vcltp (not recommended)
        • By default, the counters that are marked as deprecated or notInMOM are not included by the pcr command. This behaviour can be changed by setting the uservariable exclude_deprecated to 0
        
        Interaction with OSSRC/ENM:
        Scanners/Jobs created from moshell/AMOS on a node controlled by OSS/ENM will be automatically deleted by OSS/ENM after a few minutes. It is possible to avoid this by:
        • Creating the PM scanner with the command "pcrp", since PREDEF scanners are not touched by OSS/ENM. To delete predefined scanner, use "pdelp"
        • Or, in the case of OSSRC, setting the OSSRC setting scannerConfigMaster to OFF
        
        Format of the counter file:
        The spaces at the beginning of the line are not necessary, they are just shown for readability purposes. To comment out some lines, just precede the line with a hash sign (#). Any words after the first word are ignored.
        
        Example:
        AtmPort
            pmReceivedAtmCells
            pmSecondsWithUnexp
        UtranCell
            pmCellDowntimeAuto
            pmCellDowntimeMan
            pmChSwitchDch128Fach
            pmChSwitchDch384Fach
            pmChSwitchDch64Fach
        
        It is also possible to take the printout from pmom as is. This will work as well and saves having to do any editing.
        #############################################
        MO Class Pm Counters
        #############################################
        UtranCell 296
            pmCellDowntimeAuto
            pmCellDowntimeMan
            pmChSwitchDch128Fach
            pmChSwitchDch384Fach
            pmChSwitchDch64Fach
            pmChSwitchFachDch
            pmChSwitchFachIdle
        
        It is also possible to use the following format for the counter file (for creating counters on MO instances where each MO instance will use a different set of counters).
        Example:
        ManagedElement=1,RncFunction=1,UtranCell=30124
            pmRes1
            pmRes2
        ManagedElement=1,RncFunction=1,UtranCell=30125
            pmRes3
        ManagedElement=1,RncFunction=1,UtranCell=30126
            pmRes2
            pmRes4
        
        It is also possible to take the printout of pgets as is. This is useful to clone an existing scanner, eg with a different rop period. Example:
        l+
        pgets <oldscanner>
        lpbl
        <oldscanner>
        pcrf <newscanner> $logfile . 300
        """,

    "4.4.15 pcrk - Create PmKpi definitions":
        """
        pcrk[f][v][d] [<kpidefinitionfile>] [<granularity>]
        
        Create PmKpi definitions on the node.
        Supported interfaces: CPP
        
        The command first generates a copy of the existing PmKpi definitions, this can then be used to restore the current PmKpi MOs if needed. Then the kpidefinition file specified in the argument is used to generate a new set of PmKpi MOs which are then activated on the specified granularity.
        
        Arguments:
        • If no argument is specified then the command will only display the current PmKpi definitions with number of KPI counter instances that are currently in use and generate a kpidefinition file based on the existing PmKpi MOs
        • The first argument is the path of the kpidefinition file on the workstation, which will be used to generate a new set of PmKpi MOs
        • The second argument is the granularity in seconds: 300, 900, or 3600. In case this argument is omitted, 900 will be used as default
        
        Options:
        f : To force activate all PmKpi MOs on the specified granularity. Without this option, any already enabled PmKpi MOs will remain on their current granularity which may be different than the specified granularity
        v : To validate a kpidefinitionfile
        d : To delete existing kpi definitions (no argument needed)
        
        Examples:
        pcrk                            # Display current PmKpi definitions with counter instances in use and generate kpidefinition file from existing PmKpi MOs
        pcrk /path/to/kpidef.txt 900    # Create PmKpi MOs from file with 15-minute granularity
        pcrk /path/to/kpidef.txt 3600   # Create PmKpi MOs from file with 1-hour granularity
        pcrkf /path/to/kpidef.txt 3600  # Force activate all PmKpi MOs on 1-hour granularity (overrides existing granularity settings)
        pcrkv /path/to/kpidef.txt       # Validate kpidefinition file without creating MOs
        pcrkd                           # Delete existing kpi definitions
        """,

    "4.4.16 pbl - Suspend scanner":
        """
        pbl <scan-filter>|<scan-proxy>
        
        Suspend a scanner. This means that counters defined in this scanner will not be recorded in XML files each granularity period.
        Supported interfaces: CPP, ECIM, YANG
        
        Examples:
        pbl 30000                       # Suspend scanner 30000
        pbl stats                       # Suspend all STATS scanners
        """,

    "4.4.17 pdeb - Resume scanner":
        """
        pdeb <scan-filter>|<scan-proxy>
        
        Resume a scanner.
        Supported interfaces: CPP, ECIM, YANG
        
        Examples:
        pdeb 30000                      # Resume scanner 30000
        pdeb stats                      # Resume all STATS scanners
        """,

    "4.4.18 pdel - Delete scanner":
        """
        pdel <scan-filter>|<scan-proxy>
        
        Delete a scanner.
        Supported interfaces: CPP, ECIM, YANG
        
        Note: Only statistics scanners can be deleted or created. Event scanners (GPEH/UETR/CTR) are fixed and can only be set.
        
        Examples:
        pdel 30000                      # Delete scanner 30000
        pdel mytest                     # Delete scanners matching "mytest"
        """,

    "4.4.19 emom - Display event list for event-based scanners":
        """
        emom [uetr|gpeh|ctr|all] [<event-filter>]
        
        Display list of events available for each kind of event-based scanner (RNC/RBS only).
        Supported interfaces: CPP, ECIM, YANG
        
        The event reference files are stored in moshell/commonjars/eventfiles and are SW dependent.
        MoShell automatically chooses the appropriate version of the event files so the user does not have to worry about this.
        
        Examples:
        emom u ranap                    # Display all ranap related events for uetr
        emom all audit                  # Display all events containing the word "audit" for all kind of event based scanners
        emom gpeh handover              # Display GPEH handover events
        emom ctr                        # Display all CTR events
        """,

    "4.4.20 pset - Set event-based scanner contents":
        """
        pset[d]
        
        Set the contents of an event-based scanner (RNC/RBS/LTE/ENB/MSRBS).
        Supported interfaces: CPP, ECIM, YANG
        
        Following syntaxes apply:
        • Set filters for UETR/UETRACE:
          pset[d] [-s/-f <ip|fqdn>:<port>] <scan-filter>|<scan-proxy> <event-filter>|<event-file>|all <imsi>
        
        • Set filters for GPEH/CELLTRACE:
          pset[d] [-s/-f <ip|fqdn>:<port>] <scan-filter>|<scan-proxy> <event-filter>|<event-file>|all [<moGroup>|<moFilter>|all] [<ue-fraction>] [<filter>=<value>]
        
        • Set filters for CTR:
          pset[d] [-s/-f <ip|fqdn>:<port>] <scan-filter>|<scan-proxy> <event-filter>|<event-file>|all <moGroup>|<moFilter> [<trigger-event>]
        
        Use the emom command to view the list of events that apply for each measurement type.
        Event scanners UETR/CTR are applicable for RNC only; UETRACE/CELLTRACE are applicable to eNB/gNB; GPEH scanners are applicable to RNC and WRBS only.
        
        The first argument is the scanner name or scanner proxy.
        The second argument indicates the list of events to include, either using regular expression matching or from a file containing one event on each line. It is possible to use negative filter (!) to exclude certain events.
        
        The following fields are optional, if no value is entered (or all in the case of GPEH/CELLTRACE utrancell-filter), no filter will be sent to the node who will then use a default setting:
        • trigger-event default=RRC_RRC_CONNECTION_SETUP
        • ue-fraction default=200
        • utrancell-filter in GPEH/CELLTRACE default=all cells
        • filter additional filters, see the list below
        
        List of additional filters that can be specified at the end of the command line with the syntax <filter>=<value>:
        • ASN1: true/false (CPP) or Include/Exclude (ECIM/COM). Only applicable for eNB/gNB
        • GUMMEI: list of gummei values separated by comma. Only applicable for eNB/gNB
        • PERIODICITY: one of 2,3,4,6,8,12,16,20,24,28,32,64 (value in seconds). If invalid value is given, then default will be 8 seconds. Only applicable for RNC RDT filters PREDEF.600XX.GPEH
        • UE_POS_MEAS_VALIDITY: one of 0 (cellDch) or 2 (allStates). If invalid value is given, default will be 0. Only applicable for RNC RDT filters PREDEF.600XX.GPEH
        • UERC: a list of UeRc numbers, eg 1-200. Any invalid or unsupported UeRc numbers will be automatically excluded from the filter. Only applicable for RNC RDT filters PREDEF.600XX.GPEH
        
        For eNB/gNB, the options -s/-f can be used to specify the output mode of the scanner:
        • s: output mode STREAM
        • f: output mode FILE_AND_STREAM
        If these options are used then the ipaddress/fqdn and port for the stream must be given as argument to the option, example: -f 10.12.45.38:3402. If these options are not specified then the output of the scanner will be to FILE only.
        
        Examples:
        pset 10000 S1 cell=2A 300       # Set a LTE CELLTRACE scanner for S1 events on cell=2A, UE fraction=300
        pset 4 X2 all ASN1=true GUMMEI=0x214365ABCD00,0x214365ABCD01  # Set a LTE CELLTRACE scanner for X2 events on all cells with filter ASN1 and GUMMEI filters
        pset 20001 ranap cell=30456     # Set a CTR scanner for ranap events on cell=30456 using the default triggering event
        pset 30006 all                  # Set a GPEH scanner for all events using no cell filter and no ue-fraction filter. All cells will be selected and the default ue-fraction will be used (200)
        pset 30006 all all 1000         # Set a GPEH scanner for all events on all cells using the ue-fraction 1000
        pset 30004 handover 304[0-6] 1000  # Set a GPEH scanner for all events matching "handover" on cells 3040 to 3046 with ue-fraction=1000
        pset 30004 nbap mycellgroup     # Set a GPEH scanner for all nbap events on all cells of the MO-group mycellgroup
        pset 10002 rrc|nbap!connection 123456789012345  # Set a UETR scanner on imsi 123456789012345, for all events matching "rrc" or "ranap" but not "connection"
        pset 30005 .!rrc_paging_type_1  # Set a GPEH scanner for all events except RRC_PAGING_TYPE_1
        pset 30005 ~/myevents.txt       # Set a GPEH scanner for all events listed in /myevents.txt, no filter to be used for the cells nor the ue-fraction
        pset 10004 -s 10.34.75.12:5443 . all 1000  # Set a LTE CELLTRACE scanner for all events, without a cell filter and with UE fraction=1000, output stream to ip 10.34.75.12 and port 5443
        pset 60000 ^measurement cell=iub-10 1000 PERIODICITY=4 UE_POS_MEAS_VALIDITY=2 UERC=22,24-25,100-200  # Set a RNC RDT scanner for all measurement events, on cell iub-10 with UE fraction 1000, periodicity 4 seconds
        
        Note: The d option ("debug") can only be used on its own. The syntax of psetd is: psetd <scanner> <event-file> where the format of the event-file shall be as per above. The purpose of psetd is to test an event file and identify any events that are not supported by the node SW. The functionality of psetd is implemented as an moshell script, the script can be seen in moshell/commonjars/scripts/psetd.mos. The psetd command is called via an alias listed in the moshell file. Type alias to see the list of aliases. This shows that the user can define any new commands they need by adding an alias in the .moshellrc which will point to a script file. The parameters to the command will be sent to the script file via the positional parameters $1, $2, $3, etc. The variable $0 will be set to the whole line contents. See h run for info.
        
        Note: For RBS GPEH, the utrancell and ue-fraction fields are not applicable. If the event-filter does not match any events, the RBS GPEH scanner will be set to empty.
        """,

    "4.4.21 pmXtab - Cross-tabulate PM counter values":
        """
        pmXtab [options]
        Cross-tabulate and aggregate PM counter values from ROP files
        Supported interfaces: CPP, ECIM, YANG
        
        Advanced tool for custom PM data processing and aggregation
        Run 'moshell/pmXtab --help' for detailed options
        
        Common use: Called internally by pmx/pmr commands
        Direct use: For custom aggregation patterns not covered by pmx
        
        Examples:
        pmXtab --help                   # Show all options
        pmx command uses pmXtab internally for data processing
        """,

    "4.4.22 pmom collectionmethod/aggregation - Show collection methods":
        """
        mom \.(collectionmethod|aggregation) .
        Show counter collection methods and aggregation rules (COM nodes)
        Supported interfaces: ECIM, YANG
        
        Collection methods: CC (Cumulative Counter), GAUGE, SI (Status Inspection), DER (Discrete Event Registration)
        Aggregation rules: How counters are aggregated across multiple instances
        
        Examples:
        mom \.collectionmethod .        # Show all collection methods
        mom \.aggregation .             # Show all aggregation rules
        """,

    "4.4.23 PM user variables - Control PM command behavior":
        """
        Key PM-related user variables (set with 'uv' command):
        
        pm_wait=25                      # Interval in seconds for pdiff command (default 25)
        pm_logdir=<path>                # Custom directory for PM files storage
        include_nonpm=0                 # Include non-PM attributes in scanners (0=no, 1=yes)
        exclude_deprecated=1            # Exclude deprecated counters from pcr (0=no, 1=yes)
        yang_pget_delta=0               # vCU/vDU counter behavior (0=latest, 1=delta since last ROP)
        dcg_name_utc=0                  # DCG zipfile timestamp (0=local, 1=UTC)
        tz_option=                      # Default timezone offset for pmx/pmr (e.g., -tz +10)
        
        Examples:
        uv pm_wait=30                   # Set pdiff interval to 30 seconds
        uv pm_logdir=/custom/path       # Set custom PM log directory
        uv include_nonpm=1              # Allow config attributes in scanners
        uv yang_pget_delta=1            # Show delta values for vCU/vDU
        uv tz_option="-tz +8"           # Default to UTC+8 timezone
        """,

    "4.4.24 PM file locations and formats":
        """
        Default PM file locations:
        
        Workstation:
        ~/moshell_logfiles/logs_moshell/pmfiles/<nodeip>/  # ROP files fetched from node
        ~/moshell_logfiles/logs_moshell/pmfiles/<nodeip>/<date_time>/  # Processed results
        
        Node (CPP):
        /c/pm_data/                     # Statistics ROP files (XML)
        /d/loadmodules/CXC*/pms/        # PM scanner definitions
        /c/gpeh_data/                   # GPEH ROP files
        /c/uetr_data/                   # UETR ROP files
        /c/kpi_data/                    # PmKpi ROP files (if PmKpi enabled)
        
        Node (COM/ECIM):
        /rop/                           # Statistics ROP files (XML)
        /c/pm/                          # PM configuration
        /c/lrat/celltrace/              # CellTrace ROP files
        /c/lrat/uetrace/                # UeTrace ROP files
        
        Node (YANG):
        /rop/                           # Statistics ROP files (XML)
        
        ROP file naming:
        CPP: A<date>.<time>-<date>.<time>_<scanner>.xml[.gz]
        COM: A<date>.<time>-<duration>_<jobname>.xml[.gz]
        
        Examples:
        A20230815.1200-20230815.1215_USERDEF-stats.STATS.xml  # CPP 15-min ROP
        A20230815.1200+0200-0900_PmJob-1.xml.gz               # COM 15-min ROP (gzipped)
        """,

    "4.4.25 PM troubleshooting tips":
        """
        Common PM issues and solutions:
        
        Issue: Counters show -1 or -2 values
        Solution: Check with pmxs to see suspected faulty counters, verify scanner configuration
        
        Issue: Duplicate counter instances in ROP files
        Solution: Use pgets/pgetsm to find counters in multiple scanners, remove duplicates
        
        Issue: pmx/pmr shows no data
        Solution: Check if scanners are active (pst), verify ROP files exist, check time range
        
        Issue: Scanner creation fails on OSS/ENM node
        Solution: Use pcrp to create PREDEF scanner (not deleted by OSS/ENM)
        
        Issue: pget not working
        Solution: Try spget (slower but handles exceptions), check if MO class supports PM
        
        Issue: Event scanner not collecting data
        Solution: Verify scanner state (pst), check event filter (pgets), validate events (emom)
        
        Issue: ROP files not generated
        Solution: Check scanner state (pst), verify granularity period, check disk space
        
        Issue: KPI calculation shows N/A
        Solution: Verify all counters in formula exist and are active, check for division by zero
        
        Useful commands:
        pst . act                       # List active scanners
        pgetsn .                        # Show counter instances per scanner
        pgetsm . 2                      # Find duplicate counters
        pmxs -m 0.25                    # Show suspected faulty counters
        pgets <scanner>                 # Show scanner contents
        emom <type> <filter>            # Verify event availability
        """,
}
