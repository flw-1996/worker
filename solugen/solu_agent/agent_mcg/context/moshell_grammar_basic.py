"""
🚫 CRITICAL WARNING 🚫
EXAMPLES IN THIS FILE ARE SYNTAX REFERENCE ONLY - NEVER COPY THEM TO USERS!
YOU MUST generate commands based on ACTUAL user requirements, NOT these examples.
These are TEMPLATES showing MoShell format - adapt them to user specific MO names, attributes, and values.
"""

MO_GROUP_COMMANDS = {
    "1. Load MO Tree":
        """
        lt all                # Load all MO trees
        lt nrcelldu          # Load specific MO tree by pattern
        """,

    "2. Create MO Group - Pattern":
        """
        ma <groupName> <pattern>
        ma cellGroup GNBDUFunction=1,NRCellDU=    # Add all MOs under GNBDUFunction=1,NRCellDU=
        ma test atmport.*24-1
        """,

    "3. Create MO Group - Attribute Filter":
        """
        ma <groupName> <moClass> <attribute> <value>
        ma test GNBDUFunction=1,NRCellDU= operationalState$ 0           # Filter by operationalState=0
        """,

    "4. Create MO Group - Proxy Numbers":
        """
        ma <groupName> <proxy1> <proxy2> ...
        ma test 34 58 42
        """,

    "5. List MO Group":
        """
        lma <groupName> <pattern>  # List with LDN
        ma <groupName> <pattern>   # List with RDN only
        """,

    "6. Remove from MO Group":
        """
        mr <groupName> <pattern>   # Remove matching MOs
        mr <groupName> all         # Clear group before ma
        """,

    "7. Use MO Group in For Loop":
        """
        lt nrcelldu
        ma cellGroup nrcelldu
        for $mo in cellGroup
            get $mo operationalState$ > $state
            print "State: $state"
        done
        """,

    "8. Wait Until Attribute Value":
        """
        zget -t <timeout> -i <interval> <mo> <attr> <expectedValue>
        zget -t 30 ,eutrancellfdd= operationalState$ 1
        zget -n 10 -i 5 ,cell= administrativestate 0
        
        Check return code:
        zget -t 30 ,cell=1 operationalState$ 1
        if $returncode = 0
            ### "Success"
        else
            ### "Timeout"
        fi
        """,

}

MOSHELL_CMD_SYNTAX = {
    "1. Struct type: attr1=val1,attr2=val2,attr3=val3":
        """
        set NRSectorCarrier=1 configuredMaxTxPower 10000
        set GNBDUFunction=1,NRCellDU=1 sNSSAIList sd=3,sst=1
        # Set specific UP uri and password
        set SwM=1,UpgradePackage=CXP2010174/98-R19A35 uri sftp://tb-user@10.163.174.171/home/tb-user/CXP2010174_98-R19A35
        set SwM=1,UpgradePackage=CXP2010174/98-R19A35 password cleartext=true,password=Tall12@
        """,

    "2. MoRef type: Use MO LDN without ManagedElement=1":
        """
        set Equipment=1,RiLink=1 riPortRef1 FieldReplaceableUnit=BPU-1,RiPort=D
        """,

    "3. Array of MoRefs: Separate elements with spaces":
        """
        set <mo> <attr> loadmodule=oms loadmodule=vbjorb
        acc aal2pathdistributionunit=1 addPath aal2pathvcctp=csa aal2pathvcctp=csb
        """,

    "4. Array of Struct: Separate elements with semicolons":
        """
        set <mo> <attr> mcc=300,mnc=23,mnclength=2;mcc=345,mnc=32,mnclength=2
        """,

    "5. Array of primitives (int/long/float/string/boolean): Separate with commas or spaces":
        """
        set <mo> <attr> 10,10,10,10,10,10,10,10,10
        set <mo> <attr> true,true,false,true
        """,

    "6. Array of integers with ranges: Use dash for ranges":
        """
        set IpInterface=1,DscpGroup=1 dscpValues 1-5,23-26
        """,

    "7. Print commands: pr vs lpr":
        """
        pr: Print MO RDN only (Relative Distinguished Name)
        lpr: Print both RDN and LDN (Local Distinguished Name)
        """,

    "8. MO group commands: ma vs lma":
        """
        Syntax: ma[i]/lma[i] <moGroup> <moGroup>|<moFilter>|<proxy(s)>|all [<attribute-filter>] [<value-filter>]
        Add MO(s) to an MO group
        ma: Match against RDN
        lma: Match against LDN
        mai/lmai: Use geti instead of get (include internal attributes)
        
        Basic usage:
        ma test atmport.*24-1                    # RDN match
        lma test atmport.*24-1                   # LDN match
        ma test 34,58,42                         # Proxy IDs
        
        Attribute filtering:
        ma test atmport operationalst 0          # Non-MoRef attribute
        ma test atmport physpathterm             # MoRef attribute (get referenced MOs)
        ma test atmport physpatherm slot=23      # MoRef with value filter
        mai test sectorcarrier= noOfUsedTxAntennas ^1$  # Regex match
        
        Two-step filtering:
        ma test all operational 0                # Get all disabled MOs
        ma test1 test administ 1                 # From test, get unlocked ones
        
        lma test subrack=ms,slot=10,program loadmodule  # MoRef via LDN
        """,

    "9. Remove MO group commands: mr vs lmr":
        """
        Syntax: mr/lmr <moGroup> <moGroup>|<moFilter>|<proxy(s)>|all [<attribute-filter>] [<value-filter>]
        mr: Remove MO group or remove MOs from group (match against RDN)
        lmr: Remove MO group or remove MOs from group (match against LDN)
        Note: MOs are NOT deleted, only removed from the group
        """,

    "10. Proxy specification":
        """
        Individual proxies: pr 0 2 5 or get 1 3 7 attribute
        Proxy range ascending: pr 4-10 or acc 10-20 restart
        Proxy range descending: pr 10-4 or del 20-10
        """,

    "11. MOM commands (MO Model information)":
        """
        Syntax: mom[abcdfloprtuxin] [<moclass/struct/enum>] [<attribute/action>] [<attr-type>] [<attr-flags>] [<description>]
        Print description of MO Classes, CM/FM Attributes, Actions, Enumerations and Structures
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        a       Show only application MOs
        b       Show default attribute values
        c       Show MO class and all children/grandchildren
        d       Shorter printout without description
        f       Show attribute flags (with b/r/l)
        i       Show only EricssonOnly attributes
        l       Show attribute value lengths
        p       Show only platform MOs (CPP)
        r       Show valid attribute value range
        x       Show unidirectional/bidirectional MO relationships
        t       Show MO containment relationships in tree format
        tl      Show MO containment relationships in LDN format
        n       Show MO LDN instead of class (COM only)
        
        Auto-created variables:
        $moclass_filter     Regex matching printed MO classes
        $attrib_filter      Regex matching printed attributes
        
        MO Tree view (momt):
        momt                All valid LDNs, parents, children
        momto               Parent table only (MOs over)
        momtu               Children table only (MOs under)
        momtl               LDN table only
        
        Examples:
        momt                                    # View whole MO tree
        momt atmp                               # View parents/children of AtmPort
        mom atmp                                # Description of AtmPort MO
        momcd atmp                              # List all classes under AtmPort
        momc atmp                               # Description of classes under AtmPort
        mom vcl                                 # Description of VclTp class
        mom vcl .                               # All attributes of VclTp
        momdi . . . !readonly                   # EricssonOnly non-readOnly attributes
        momd . restart                          # Attributes/actions matching restart
        momd . . struct                         # Struct type attributes/actions
        momd . . . restricted                   # Attributes with restricted flag
        momd utrancell . . !restricted|readonly # UtranCell non-restricted/readonly
        momd . . . . license                    # MOs/attributes with license in description
        mom . . . . license                     # View description of license-related items
        momd restart .                          # Structs/enums matching restart
        mom restart .                           # Description of restart structs/enums
        momd . . enumref:admst                  # Attributes of type enumRef:AdmState
        mom adminproductda .                    # Struct members in AdminProductData
        momd . . sequence:moref restricted      # sequence:moRef with restricted flag
        momb utrancell                          # Default values for UtranCell
        mombf utrancell . . !restricted         # Defaults for non-restricted attributes
        mombr . power|pwr                       # Defaults/ranges for power attributes
        momx                                    # Show MO relationships
        momx iublink                            # Relationships to/from IubLink
        momx iublink.*utrancell|utrancell.*iublink  # IubLink-UtranCell relationships
        momx reservedby                         # Relationships via reservedBy
        mom . . ^moref                          # All moRef attributes
        get . $attrib_filter                    # Get values for filtered attributes
        
        Note: Use $moclass_filter and $attrib_filter with get/kget commands
        Note: kget allows direct MOM filtering via command arguments
        """,

    "12. Horizontal get: hget vs lhget":
        """
        Syntax: hget[c][d][m][i]/lhget[c][d][m][i] <moGroup>|<moFilter>|<proxy(s)> [<attr-filter>] [<value1-filter>] [<value2-filter>]
        Print attributes horizontally (one line per MO instead of one line per attribute)
        hget: Match against RDN
        lhget: Match against LDN
        Options: c=CSV format, d=full LDN, m=single table, i=internal attributes
        Attribute filter: Use | to separate multiple attributes, @ for struct members
        Value filter: Use . for any value, !value to exclude, ^pattern for regex
        Examples:
        hget reliableprogramuniter slot|operational - Print multiple attributes
        hget reliableprogramuniter slot|operational slot=10 . ^2 - Filter by values
        hget loadmodule type|productdata@name - Print struct member only
        hgetm port state - Print all in single table
        Slow version: shget/lshget (reads one attribute at a time)
        """,

    "13. Exportable get: kget vs lkget":
        """
        Syntax: kget[m]/lkget[m] [<moGroup>|<moFilter>|<proxy(s)>] [<attr-filter>] [<attr-type>] [<attr-flag>] [<attr-description>]
        Export attributes in format for external tools (MCOM, CCT, ETRAN)
        kget: Match against RDN
        lkget: Match against LDN
        Option m: Read via MibManager (CPP nodes only)
        Filters (same as mom command):
        - Argument 2: Attribute filter (regex)
        - Argument 3: Attribute type filter (e.g., moref, struct)
        - Argument 4: Attribute flag filter (e.g., ericsson, readonly)
        - Argument 5: Attribute description filter (regex)
        Examples:
        kget - Print all MO attributes
        kget !relation= - Exclude MOs with RDN matching relation=
        kget . . moref - Print only moref type attributes
        kget . . . ericsson - Print only ericsson flag attributes
        kget . . . . dbm - Print attributes with description matching dbm
        Slow version: skget/lskget (reads one attribute at a time)
        """,

    "14. Wait until attribute value: zget vs lzget":
        """
        Syntax: zget/lzget [-n <number>] [-t <timeout>] [-i <interval>] <moGroup>|<moFilter>|<proxy(s)> <attribute> <value>
        Read attribute(s) repeatedly until value matches the expected value
        zget: Match against RDN
        lzget: Match against LDN
        
        Options:
        -t <timeout>   Timeout in seconds (stop if not reached)
        -i <interval>  Interval between checks in seconds (default: 5 seconds)
        -n <number>    Minimum number of MOs that should reach the value (default: all)
        
        Return code stored in $returncode:
        0 = Success (attribute reached expected value)
        1 = Failed (no MOs found or timeout reached)
        
        Examples:
        zget -t 30 ,eutrancellfdd= operationalstate 1
        # Wait max 30 seconds for all EUtranCellFDD to reach operationalstate=1
        
        zget -n 1 ,eutrancellfdd= operationalstate 0
        # Wait until at least 1 EUtranCellFDD reaches operationalstate=0
        
        zget -t 60 -i 10 ,nrcelldu= operationalState$ 1
        # Wait max 60 seconds, check every 10 seconds for all NRCellDU to reach operationalState$=1
        
        Usage with return code:
        zget -t 30 ,cell=1 operationalState$ 1
        if $returncode = 0
            ### Success: Cell enabled
        else
            ### Failed: Timeout or error
        fi
        """,

    "15. Check MO state: st vs lst":
        """
        Syntax: st/lst <moGroup>|<moFilter>|<proxy(s)>|all [<state-filter>]
        Print operationalState and administrativeState side-by-side
        st: Match against RDN
        lst: Match against LDN
        
        State filter matches both operationalState and administrativeState
        
        Examples:
        st                      # View state of all MOs
        st all dis              # View all disabled MOs
        lst equip dis           # View all disabled MOs under Equipment
        st all 1.*0             # View all MOs: unlocked AND disabled
        st all ^0               # View all locked MOs
        lst sector              # View state of all MOs under Sector
        lst cell                # View state of all channels in all cells
        lst cell=120            # View state of cells starting with 120
        
        Common state patterns:
        ^1      Enabled (operationalState=1)
        ^0      Disabled (operationalState=0)
        1.*0    Unlocked but disabled (administrativeState=1, operationalState=0)
        0.*     Locked (administrativeState=0)
        dis     Contains "dis" (disabled)
        """,

    "16. Print product data: prod":
        """
        Syntax: prod <moGroup>|<moFilter> [<productdata-filter>]
        Print productData attribute in one row per MO (similar to hget <mo> productdata)
        Supported interfaces: CPP only
        
        Examples:
        prod loadmodule                 # Print productData of all LoadModule MOs
        prod loadmodule cxc1320784      # Print LoadModule MOs matching product identity
        prod slot                       # Print productData of all Slot MOs
        prod subrack                    # Print productData of all Subrack MOs
        
        Find MO classes with productData attribute:
        mom all all struct:.*productdata
        
        Common MO classes with productData:
        - LoadModule
        - Slot
        - Subrack
        - PiuType
        """,

    "17. View linked MOs: lk vs llk":
        """
        Syntax: lk/llk <moGroup>|<moFilter>|<proxy(s)>
        View all MOs linked to an MO and their states (administrativeState and operationalState)
        lk: Match against RDN
        llk: Match against LDN
        
        Examples:
        lk mtp3bsrs=            # View all core network interface stacks
        lk ranap=cs             # View all MOs linked to Ranap=cs
        lk iublink=iub-12       # View all MOs linked to IubLink=iub-12
        lk atmport=ms-24-1      # View all MOs linked to AtmPort=ms-24-1
        lk eutrancellfdd=1a     # View all MOs linked to EUtranCellFDD=1a
        """,

    "18. Set attribute: set vs lset (with options m/c/1/1x/i/p)":
        """
        Syntax: set[m][c][1][1x][i][p]/lset[m][c][1][1x][i][p] <moGroup>|<moFilter>|<proxy(s)> <attribute> [<value>]
        Set attribute value on one or several MOs
        set: Match against RDN
        lset: Match against LDN
        Note: Only non-readOnly and non-restricted attributes can be set
        
        Options (cannot be combined):
        m   Set multiple attributes on same MO in single transaction
        1   Set one attribute on multiple MOs in single transaction
        1x  Set multiple attributes on multiple MOs in single transaction (requires commit)
        c   Set attribute to its current value (no value needed)
        i   Set via internalmomwrite (MSRBS only)
        p   Prompt for value (useful for passwords)
        
        Basic examples:
        set cell primarycpichpower 250              # Set on all cells
        lset uerc= sirmin 60                        # Set on all MOs under uerc
        lset ms,slot=1,pluginunit=1$ userlabel     # Set empty value
        set mtp3bspitu sppriority prioslt=2        # Set struct attribute
        
        Option m (multiple attributes, one MO, one transaction):
        setm utrancell=3012 locationarearef locationarea=9
        servicearearef locationarea=9,servicearea=1
        routingarearef locationarea=9,routingarea=1
        
        Option 1 (one attribute, multiple MOs, one transaction):
        set1 ^eutrancellfdd= tac 1280              # Set tac on all EUtranCellFDD
        
        Option 1x (multiple attributes, multiple MOs, requires commit):
        set1x NRCellDU=1 subcarrierSpacing 15
        set1x NRCellDU=1 ssbSubcarrierSpacing 15
        set1x NRSectorCarrier=1 arfcnDL 460000
        set1x NRSectorCarrier=1 arfcnUL 420000
        commit
        
        Option c (set to current value):
        setc iublink= preferredsubrackref          # Evenly spread sites across modules
        
        Option i (internalmomwrite):
        seti . loadCtrlPrioOfMta false             # Set via internalmomwrite
        """,

    "19. Set with regex attribute filter: eset vs leset (with options c/1)":
        """
        Syntax: eset[c][1]/leset[c][1] <moGroup>|<moFilter>|<proxy(s)> <attribute-filter> [<value>]
        Set attributes using regex matching on attribute name (all matching attributes affected)
        eset: Match against RDN
        leset: Match against LDN
        
        Options:
        c   Set attribute to its current value
        1   Set one attribute on multiple MOs in single transaction
        
        Examples:
        eset . featurestate 1                      # Activate all features (featureStateXXX)
        eset1 ^enodebf|^eutrancellfdd plmn mcc=240,mnc=99,mnclength=2
        # Change plmn on ENodeBFunction and EUtranCellFDD in one transaction
        """,

    "20. Set restricted attribute or change MOid: rset vs lrset (with options 1/s)":
        """
        Syntax: rset[1][s]/lrset[1][s] <moGroup>|<moFilter>|<proxy(s)> <attribute> [<value>]
        Set restricted attribute (only settable at creation) or change MO identity
        rset: Match against RDN
        lrset: Match against LDN
        
        How it works: Delete MO (rdel/lrdel) then recreate with new value
        Note: Only works on MO classes supported by rdel command (type 'h rdel' for list)
        
        Options:
        1   Create MO in single transaction (ECIM/COM and YANG only, not CPP)
        s   Perform soft-lock before deletion
        
        Examples:
        rset unisaaltp=.*1004 unisaalprofileid unisaalprofile=win30a
        # Change restricted attribute
        
        rset utrancell=cell123 utrancellid cell456
        # Change MOid (attribute name = MOclass + "id")
        """,

    "21. Lock MO: bl vs lbl (with options s/1)":
        """
        Syntax: bl[s][1]/lbl[s][1] [-t <timeout>] <moGroup>|<moFilter>|<proxy(s)>
        Lock MOs by setting administrativeState to 0 (hard-lock) or 2 (soft-lock)
        bl: Match against RDN
        lbl: Match against LDN
        Note: Use deb/ldeb to unlock (set administrativeState to 1)
        
        Options:
        s   Soft-lock (administrativeState=2, grace period before lock)
        1   Lock multiple MOs in single transaction
        
        Switches:
        -t <timeout>   Timeout in seconds for soft-lock (auto hard-lock after timeout)
        
        Examples:
        bl aal2.*ca[246]                    # Lock aal2paths ca2, ca4, ca6
        lbl subrack=ms,slot=19              # Lock all MOs under slot 19
        bl 234 256 248                      # Lock proxies 234, 256, 248
        bl board_01500                           # Lock board (slot 15)
        bls board_01500                          # Soft-lock board
        bl1 cell                            # Lock all cells in one transaction
        bls -t 30 ,eutrancellfdd=           # Soft-lock LTE cells, hard-lock after 30 seconds
        """,

    "22. Unlock MO: deb vs ldeb (with option 1)":
        """
        Syntax: deb[1]/ldeb[1] <moGroup>|<moFilter>|<proxy(s)>
        Unlock MOs by setting administrativeState to 1
        deb: Match against RDN
        ldeb: Match against LDN
        Note: Use bl/lbl to lock MOs
        
        Options:
        1   Unlock multiple MOs in single transaction
        
        Examples:
        ldeb subrack=ms,slot=19             # Unlock all MOs under slot 19
        deb board_01900                          # Unlock board (slot 19)
        deb1 cell                           # Unlock all cells in one transaction
        """,

    "23. List MO actions: acl vs lacl":
        """
        Syntax: acl/lacl <moGroup>|<moFilter>|<proxy(s)>|all [<action-filter>]
        List available actions on MOs
        acl: Match against RDN
        lacl: Match against LDN
        
        Examples:
        acl all restart                     # View all restart actions
        acl all [^(restart)(eteloopback)]   # View all actions except restart and eteloopback
        acl sync                            # View actions on Synchronization MO
        acl SwM=1,UpgradePackage=           # View all actions under MO SwM=1,UpgradePackage=
        """,

    "24. Execute MO action: acc vs lacc (with options e/n/y)":
        """
        Syntax: acc[e][n][y]/lacc[e][n][y] <moGroup>|<moFilter>|<proxy(s)>|all <action>
        Execute action on MOs (parameters will be prompted if needed)
        acc: Match against RDN
        lacc: Match against LDN
        
        Options:
        n   No prompt, parameters given on command line (e.g., accn 0 manualrestart 0 0 0)
        e   Struct parameters prompted separately for each member
        y   Allow empty value at prompt (parameter not included in action)
        
        Struct parameter syntax: attr1=val1,attr2=val2,attr3=val3
        
        Examples:
        accn Equipment=1,FieldReplaceableUnit=BPU-1 restartUnit 1 0 0     # Cold restart BB/DU with parameters on command line
        acc 0 restartUnit                   # Restart BB/DU with prompt
        lacc atmport=ms-24-1 eteloopback    # End-to-end loopback
        acc sync addSyncRefResource         # Add sync reference

        """,

    "25. Create MO: cr (with options e/n/1x)":
        """
        Syntax: cr[e][n][1x] <ldn>
        Create MO (prompts for mandatory and restricted attributes)
        Note: LDN does not need ManagedElement=1, case-insensitive for MO class
        
        Options:
        e   Struct parameters prompted separately for each member
        n   Manual input mode: enter any attribute name and value, type 'end' when done
        1x  Create multiple MOs in single transaction (requires commit, COM/YANG only)
        
        Struct attribute syntax: attr1=val1,attr2=val2,attr3=val3
        Empty value: Type 'null' or 'd' for default
        Abort: Press <enter> at prompt
        
        Examples:
        cr1x GNBDUFunction=1,DU5qiTable=1
        cr1x GNBDUFunction=1,DU5qiTable=1,DU5qi=1
        commit
        
        Note: Use 'u+s, del <mo>, u-' to generate creation script, edit undocommandfile
        """,

    "26. Delete MO: del vs ldel (with options b/1x)":
        """
        Syntax: del[b][1x]/ldel[b][1x] <moGroup>|<moFilter>|<proxy(s)>
        Delete MOs (requires empty reservedBy and no children, else use rdel/lrdel)
        del: Match against RDN
        ldel: Match against LDN
        Note: Prints MOs to delete, asks confirmation, removes from proxy list
        
        Options:
        b   Bypass auto-lock (some MOs require LOCKED state before deletion)
        1x  Delete multiple MOs in single transaction (requires commit, COM/YANG only)
        
        Special syntax:
        %<filter>       Delete MO and all children (children first)
        %<moGroup>      Delete MO group in reverse proxy order
        <proxy2>-<proxy1>  Delete proxies in reverse order
        
        Examples:
        del 46-22                           # Delete proxies 46 to 22 in reverse order
        ldel %ms,slot=20,plug               # Delete programs first, then PIU
        del %mymogroup                      # Delete MO group in reverse proxy order
        del1x GNBDUFunction=1,DU5qi=1
        del1x GNBDUFunction=1,DU5qiTable=1
        commit
        
        Note: Auto-locks before deletion (PlugInUnit, EUtranCell, etc.) unless 'b' option used
        """,

    "27. Recursive delete MO: rdel vs lrdel":
        """
        Syntax: rdel/lrdel <moGroup>|<moFilter>|<proxy(s)>
        Delete MOs together with children and reserving MOs (recursive deletion)
        rdel: Match against RDN
        lrdel: Match against LDN
        Note: Finds all related MOs, presents list, asks confirmation
        
        Behavior:
        - For supported MO classes: Recursively deletes related MOs
        - For other MO classes: Acts like regular 'del' command
        
        Supported MO classes (recursive deletion):
        AtmPort, IubLink, UtranCell, EUtranCellFDD, EUtranCellTDD, NRCellDU, NRSectorCarrier,
        SectorCarrier, SectorEquipmentFunction, Aal2PathVcctp, VclTp, VplTp, UniSaalTp,
        ExternalUtranCell, ExternalEUtranCellFDD, ExternalGsmCell, IpEthPacketDataRouter, etc.
        
        Examples:
        rdel iublink=iub-12                 # Delete IubLink and all related MOs
        lrdel ,eutrancellfdd=1a             # Delete EUtranCellFDD and related MOs
        rdel nrcelldu=cell1                 # Delete NRCellDU and related MOs
        
        Note: Type 'h rdel' for complete list of supported MO classes
        """,

    "28. Generate MO script: gm vs lgm (with options c/d)":
        """
        Syntax: gm[c][d]/lgm[c][d] <moGroup>|<moFilter>|<proxy(s)>
        Generate MO creation/deletion script (output is command file)
        gm: Match against RDN
        lgm: Match against LDN
        
        Options:
        c   Generate MO creation script (parents/referenced MOs created first)
        d   Generate MO deletion script (children/reserving MOs deleted first)
        
        Notes:
        - Default: Uses 'crn' command (set uv use_crn=0 to use 'cr' instead)
        - Convert to trun format with 'u!' command
        
        Examples:
        lgmc equipment=1                    # Generate creation script for all MOs under Equipment=1
        gmd subrack=1,slot=2,pluginunit=1   # Generate deletion script for PlugInUnit
        """,

    "29. System constants: sc (with options g/w/d)":
        """
        Syntax: sc[g][w][d] [<parameterlist>|all] [<namespacelist>|all]
        Read/Write/Reset SystemConstants on RBS/ERBS/MSRBS
        Supported interfaces: CPP, ECIM only
        
        Options:
        g   Get (read) system constants
        w   Write (set) system constants
        d   Default (reset) system constants
        
        Syntax patterns:
        scg [<const>] [<namespace>] [> $var]           # Read constants
        scw const1:val1,const2:val2,... [<namespace>]  # Write constants
        scd const1,const2,... [<namespace>]            # Reset constants
        scd all [<namespace>]                          # Reset all constants
        
        Examples:
        scg                                 # Read all system constants
        scg 915                             # Read constant 915
        scg 915 > $var                      # Read constant 915 to variable
        scg RP28 NR-FR1-C1 > $var           # Read RP28 in namespace NR-FR1-C1
        scw 915:14                          # Set constant 915 to 14
        scw 915:14,2102:1,2085:1            # Set multiple constants
        scw RP28:1,PP32:0 default,NR-FR1-C1 # Set in multiple namespaces
        scd 915                             # Reset constant 915
        scd 915,2102,2085                   # Reset multiple constants
        scd RP28,PP32 all                   # Reset in all namespaces
        scd all                             # Reset all constants
        scd all all                         # Reset all in all namespaces
        
        Note: Namespace only for MSRBS >= 20.Q1 RP/RC SCs (check with 'bbrs sysconst')
        """,

    "30. MO list sorting: s+/s++/s-/s?":
        """
        Sort MO list in alphabetical order instead of proxy order
        Affects all MO commands (pr, get, set, st, etc.)
        
        Commands:
        s+    Sort by LDN alphabetically (sort_proxy=1)
        s++   Sort by MO class alphabetically (sort_proxy=2)
        s-    Sort by proxy number - default (sort_proxy=0)
        s?    Check current sorting status
        
        Examples:
        s+                                  # Activate LDN alphabetical sorting
        pr uerc=                            # MOs now sorted: UeRc=0, UeRc=1, UeRc=2...
        s++                                 # Activate MO class alphabetical sorting
        s-                                  # Revert to proxy number sorting
        s?                                  # Check if sorting is active
        
        Note: Set default in ~/.moshellrc with 'sort_proxy=1' or 'sort_proxy=2'
        """,

    "31. Undo mode: u+/u+s/u-/u?/u!/u!!":
        """
        Handle undo mode for cr/del/rdel/set/bl/deb/acc commands (also for MO script generation)
        
        Commands:
        u+      Start undo mode (saves MO data, generates undo file on stop)
        u+s     Start simulated undo mode (simulates operations, generates del/create files)
        u-      Stop undo mode (generates undo file)
        u?      Check if undo mode is active
        u!      Convert file formats (.mos ↔ .xml/.mo, .log Right .mos)
        u!!     Convert .mos to .mo with transaction tags every 300 operations
        
        Undo mode tracks: cr, del/ldel/rdel/lrdel, bl/lbl/deb/ldeb, set/lset, acc/lacc
        
        Generated files (stored in variables):
        $undologfile            Log of operations
        $undodelcommandfile     Deletion commands (simulated mode only)
        $undocommandfile        Undo/creation commands
        $undotrunfile           Trun format .mo (CPP, from u!)
        $undoxmlfile            Netconf format .xml (COM, from u!)
        
        Conversion (u!):
        .log Right .mos files (del + create)
        .mos Right .mo (CPP trun) or .xml (COM netconf)
        .mo Right .mos (reverse conversion)
        
        Examples:
        u+                                  # Start undo mode
        set cell=1 power 100                # Operations tracked
        u-                                  # Stop, generate undo file
        u+s                                 # Start simulated mode
        del cell=1                          # Simulated, generates scripts
        u-                                  # Generate del/create files
        u! $undocommandfile                 # Convert to trun/netconf format
        u!! $undocommandfile                # Convert with transaction tags
        
        Note: Simulated mode (u+s) useful for generating MO creation scripts
        """,

    "32. Run command file: run (with options x/1/1p/1r)":
        """
        Syntax: run[x][1][1p][1r] [-l <lineNr>] <commandFile> [<var1>] [<var2>] ...
        Execute moshell command file (.mos format)
        Note: Auto-confirms (y) for lt/lc/del/bl/set commands, supports scripting variables
        
        Options:
        x   Stop on MO WRITE failure (create/delete/set/action)
        1   Execute in one transaction and commit (COM/YANG only)
        1p  Execute in one transaction, prompt for commit/rollback (COM/YANG only)
        1r  Execute in one transaction and rollback (COM/YANG only)
        
        Switches:
        -l <lineNr>   Start execution at specific line number
        
        Scripting variables:
        $0, $1, $2...   Set from command line arguments
        $errorline      Line where script stopped (option x)
        $errorcmdline   Last failed command line (option x)
        $nextcmdline    Next command to execute (option x)
        
        File format:
        - Moshell commands (one per line)
        - Comments with # sign
        - No confirmations needed (auto-entered)
        - Use <TAB> to browse file system
        
        Examples:
        run script.mos                      # Run command file
        run script.mos arg1 arg2            # With arguments ($1=arg1, $2=arg2)
        runx script.mos                     # Stop on first error
        run1 script.mos                     # Run in one transaction (COM/YANG)
        run1p script.mos                    # Run, prompt for commit/rollback
        run -l 50 script.mos                # Start from line 50
        
        Note: For CPP one-transaction, use trun1 instead of run1
        """,

    "33. Run EMAS/MoTester script: trun (with options i/s/1/c/r)":
        """
        Syntax: trun[i][s][1][c][r] <moScript>|<http://ipaddress/script>
        Execute EMAS/MoTester format script (.mo format)
        Supported interfaces: CPP only
        Note: Halts on command failure by default, supports web server URLs
        
        Options:
        i   Ignore exceptions (continue on failure)
        s   Simulated run (verify syntax, no actual execution)
        1   Execute in one transaction, prompt for commit/rollback (use with care!)
        c   Auto-confirm transaction (with option 1)
        r   Auto-rollback transaction (with option 1)
        
        Supported commands:
        ECHO            Print text
        CREATE          Create MO
        DELETE          Delete MO
        SET             Set one attribute
        SETM            Set multiple attributes
        SETU            Set single struct member (partial struct update)
        ACTION          Execute MO action
        CHECK           Check attribute value (transactional get)
        CHECKM          Check multiple attributes (supports non-transactional)
        WAIT            Pause execution (milliseconds)
        CALL            Execute another script (absolute/relative path)
        CALLREL         Execute script relative to main script directory
        TRANSACTION     BEGIN/END transaction block
        CORBATIMEOUT    Set script idle timeout
        
        File format:
        - Comments with // at line start
        - Use <TAB> to browse file system
        - See moshell/examples/motester/ for examples
        
        Examples:
        trun script.mo                      # Run MoTester script
        truni script.mo                     # Ignore errors, continue execution
        truns script.mo                     # Simulate (syntax check only)
        trun1 script.mo                     # Run in one transaction (prompt)
        trun1c script.mo                    # Run in one transaction (auto-commit)
        trun1r script.mo                    # Run in one transaction (auto-rollback)
        trun http://10.1.1.1/script.mo      # Run from web server
        
        Warning: Option '1' can cause database corruption, use only when necessary
        """,

    "34. Poll node: pol (with options s/h/r/d/g/m/k/c/u/b/i/w/y/p)":
        """
        Syntax: pol[option] [-m <mo>] [<interval>] [<waitTime>] [<checkTime>]
        Poll node until MO service is up or operation completed
        Note: Only one option at a time, auto-reloads MOM/MIB if CV changed
        
        CPP options:
        s   Poll until telnet/ssh server is up
        h   Poll until http server is up
        r   Poll until http server is down (detect restart start)
        d   Poll until startHealthCheck action completed
        g   Poll until GeoRedundancy::functionState is IDLE
        m   Poll until /c disk mirroring completed
        k   Poll until system clock is locked
        c   Poll until ConfigurationVersion operations completed (currentMainActivity)
        u   Poll until UpgradePackage operations completed (auto-confirm if needed)
        
        COM options:
        h   Poll until COM port is up
        r   Poll until COM port is down (detect restart start)
        u   Poll until UpgradePackage operations completed (auto-confirm if needed)
        b   Poll until Brm* MO operations completed
        i   Poll until KeyFileManagement operations completed
        w   Poll until SwM MO operations completed
        y   Poll until CertM/NodeCredential MO operations completed
        p   Poll any MO with progress attribute (use -m <mo>)
        
        Arguments (optional):
        <interval>    Polling interval in seconds (default: 10 seconds)
        <waitTime>    Wait before starting poll (default: 20 seconds, 60 seconds for polu)
        <checkTime>   Wait before checking result (default: 60 seconds, for 'c'/'u')
        
        Examples:
        pol                                 # Poll until MO service is up
        polu                                # Poll until upgrade completed
        polc                                # Poll until CV operations completed
        pol 5 30 120                        # Custom intervals: 5 seconds poll, 30 seconds wait, 120 seconds check
        polp -m upgradepackage=pkg1         # Poll specific MO progress
        
        Abort: Ctrl-Z, touch <stopfile>, fg (stopfile path in window title)
        """,

    "35. Force get attribute: fget vs lfget (with option i)":
        """
        Syntax: fget[i]/lfget[i] <moGroup>|<moFilter>|<proxy(s)>|all [<attribute>]
        Read attributes not listed in MOM (f=Force)
        Supported interfaces: CPP only
        Note: Must specify exact attribute name, works if supported by node SW
        
        fget: Match against RDN
        lfget: Match against LDN
        
        Options:
        i   Read via internalmomread command (MSRBS/RCS only)
        
        Examples:
        fget ^pluginunit= resourceid        # Read resourceid attribute
        fgeti ^eutrancellfdd= loadCtrlPrioOfMta  # Read via internalmomread
        fgeti ^eutrancellfdd=7 dlCyclicPrefix > $var  # Read to variable
        
        Note: Useful for reading hidden/undocumented attributes supported by node
        """,

    "36. Extended get attribute: eget vs leget":
        """
        Syntax: eget/leget <moGroup>|<moFilter>|<proxy(s)>|all [<attribute>]
        Read attributes not listed in MOM (e=Extended)
        Supported interfaces: CPP only
        Note: Attribute name optional, can use filter, reads from extendedMOM.txt
        
        eget: Match against RDN
        leget: Match against LDN
        
        Attributes source: moshell/commonjars/extendedMOM.txt
        Note: Set uv use_extended_mom=1 to show these in get/kget/sget (default: 0)
        
        Examples:
        eget plug res                       # Read attributes matching filter
        eget ^pluginunit=                   # Read all extended attributes
        
        Note: Only shows attributes listed in extendedMOM.txt file
        """,

    "37. Slow get attributes: sget/lsget/skget/lskget/shget/lshget":
        """
        Syntax: sget/lsget/skget/lskget/shget/lshget <moGroup>|<moFilter>|<proxy(s)>|all
        Read CM/FM attributes one by one (s=Slow)
        Supported interfaces: CPP only
        Note: Slow but useful when standard get fails due to attribute exception
        
        Commands:
        sget/lsget      Slow version of get/lget
        skget/lskget    Slow version of kget/lkget (exportable format)
        shget/lshget    Slow version of hget/lhget (horizontal format)
        
        Examples:
        sget cell=1                         # Read attributes one by one
        lsget ,eutrancellfdd=               # Slow get with LDN matching
        skget loadmodule                    # Slow exportable get
        shget cell slot|operational         # Slow horizontal get
        
        Use case: When regular get command fails due to problematic attribute
        """,

    "38. Force set attribute: fset vs lfset (with option i)":
        """
        Syntax: fset[i]/lfset[i] <moGroup>|<moFilter>|<proxy(s)>|all <attribute> [<value>] [<type>]
        Set attribute not described in MOM (f=Force)
        Supported interfaces: CPP, ECIM
        Note: Must specify attribute type (except with 'i' option)
        
        fset: Match against RDN
        lfset: Match against LDN
        
        Options:
        i   Set via internalmomwrite (MSRBS/RCS only, no type needed)
        
        Attribute types:
        i    integer/long/enum
        l    longlong
        s    string
        b    boolean
        r    moref
        f    float
        t    struct
        ai   array of integer/long/enum
        al   array of longlong
        as   array of string
        ab   array of boolean
        ar   array of moref
        af   array of float
        at   array of structref
        
        Examples:
        lfset subrack=ms,slot=20,pluginunit=1$ administrativestate 0 i
        fseti ^eutrancellfdd= loadCtrlPrioOfMta false
        fset cell=1 customAttr 100 i        # Set integer attribute
        fset cell=1 customName test s       # Set string attribute
        
        Use case: When MOM is outdated or missing (e.g., MGW application)
        """,

}

OTHER_MOSHELL_CMD_SYNTAX = {
    "1. User variables: uv [<string>|<var>=value]":
        """
        Syntax: uv [<string>|<var>=value]
        Display or change moshell configuration settings (user variables)
        Supported interfaces: CPP, ECIM, YANG
        
        Usage:
        uv                  Display all user variables
        uv <string>         Display variables matching string
        uv <var>=<value>    Change variable value for current session
        uv ^<var> > $var    Store variable value in scripting variable
        
        Examples:
        uv                          # Print all variables
        uv sec                      # Print variables matching "sec"
        uv secure_shell=1           # Enable SSH for session
        uv credential               # Show credential variable
        uv ^credential > $credential    # Store credential in variable
        
        Common variables:
        secure_shell        0=telnet, 1=ssh (default: 1)
        secure_ftp          0=ftp, 1=sftp (default: 1)
        secure_http         0=http, 1=https (default: 1)
        corba_class         CORBA implementation (default: 3)
        port                CORBA port (default: 56834 unsecure, 56836 secure)
        credential          Username:password for node login
        
        Note: Variables defined in moshell file and ~/.moshellrc
        Note: Changes via uv command only affect current session
        Note: See Section 2.4 for permanent configuration in ~/.moshellrc
        """,

    "2. CV backup management: cvls/cvmk/cvms/cvset/cvrm/cvget/cvput/cvre/cvfa/cvfd":
        """
        CV (Configuration Version) backup handling via MO interface
        Supported interfaces: CPP, ECIM, YANG
        
        Common commands (CPP & COM):
        cvcu                List current CV/backup info only
        cvls [<filter>]     List all CVs/backups (with optional filter)
        cvmk <name>         Create local backup
        cvrm <name|id>      Remove backup(s) (with confirmation)
        cvget <name|id>     Export backup to workstation
        cvput <zipfile>     Import backup from workstation
        
        CPP specific:
        cvset <name|id>     Set CV as startable
        cvms <name>         Create CV and set as startable (cvmk + cvset)
        cvls1               List CVs via OSE shell (not MO service)
        cvgetf <name>       Export via FTP/SFTP (not MO action)
        cvgetd <name>       Download DB dump (dbdump.zip for SQL mode)
        cvrbrm <name>       Remove CV from rollback list
        cvfa                Activate robust reconfiguration
        cvfd                Deactivate robust reconfiguration
        
        COM/RCS specific:
        cvre <name|id>      Restore backup (= cvset + restart on CPP)
        cvrms               Remove all SYSCR backups, clear RestoreEscalationList
        cvfa                Activate failsafe backup
        cvfd                Deactivate failsafe backup
        cvfda               Deactivate failsafe, add Post_failsafe to RestoreEscalationList
        cvfdc               Deactivate failsafe, delete SYSCR backups
        
        Upgrade Package related:
        cvrmu <UP>          Remove all backups connected to specific UP
        cvgetu <UP>         Export all backups connected to specific UP
        
        Examples:
        cvls                            # List all CVs/backups
        cvls CXP9011274_R9A             # Filter by UpgradePackage
        cvmk RNC11_Final                # Create backup
        cvms RNC11_Final user comment   # Create and set startable (CPP)
        cvrm Temp                       # Remove backups matching 'Temp'
        cvrm !Final                     # Remove backups NOT matching 'Final'
        cvrm 1-15                       # Remove oldest 15 CVs
        cvget RNC11_Final               # Export to ~/moshell_logfiles/logs_moshell/cv/
        cvget 3,5,8                     # Export CV numbers 3, 5, 8
        cvput /path/to/backup.zip       # Import backup
        cvset 23                        # Set CV #23 as startable (CPP)
        cvre RNC11_Final                # Restore backup (COM)
        cvrmu CXP9011274_R9A            # Remove all CVs for specific UP
        cvgetu CXP9011274_R9A           # Export all CVs for specific UP
        cvfa                            # Activate failsafe/robust config
        cvfd                            # Deactivate failsafe/robust config
        
        Note: CV proxy Id can be used in cvrm/cvget (disable display with 'safe+')
        """,

    "2. Hardware/Software inventory: inv[hlxbpctyrgfaus]":
        """
        Syntax: inv[hlxbpctyrgfaus] [<Filter>] [<stateFilter>]
        Complete HW/SW inventory: RPUs, licensing, JVM, devices, XPs, ISL, CPRI, RF
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        h       HW info only
        l       Licensing info only
        r       Re-read from node (refresh)
        c       CSV format
        x       HW + CPRI + RF (TX/RX/VSWR, RU to Cell mapping)
        xf      x without CPRI
        xu      x without RF (only UEs)
        xt      x without RF/temperature
        xty     x without RF/temperature/SFP (quickest with g)
        xa      x with RU to Antenna/TMA/RET mapping
        xaf     x with RU to Cell AND Antenna/TMA/RET
        xtaf    xaf without TX/RX/VSWR/temperature
        b       Show BER values in CPRI tables
        s       Continuous SFP diagnostics: invs[c] <seconds>
        g       Graphical CPRI/RF connection view
        
        Arguments:
        <Filter>        Show lines matching filter (! for negative)
        <stateFilter>   Show lines matching state filter
        
        Main tables:
        - MP/BP hardware, status, disk usage
        - AuxiliaryUnits (XP) HW/SW, temperature, uptime
        - Subracks/backplanes
        - ISL links (multi-subrack nodes)
        - RDS/DOT inventory (RBS/ENB with IRU)
        - CPRI/IDL/IPL links
        - RF ports (TX/RX/VSWR, cells)
        - Feature/capacity licenses
        - Java loadmodules
        - RPU config/status
        - Programs per processor
        
        State codes:
        1=Enabled, 0=Disabled, D=Degraded, L=Locked
        
        CPRI fields:
        T       E=Electrical, O=Optical, I=Internal
        R       M=Master, S=Slave
        LENGTH  Cable length estimate (±12 minutes accuracy)
        BER     Bit Error Rate (NZ=Non-Zero)
        
        SFP diagnostics:
        TXbs    TX bias % (acceptable: 1-50%)
        TXdBm   TX power
        RXdBm   RX power
        DlLoss/UlLoss  TX-RX difference (acceptable: -1 to +3 daysB for <200 minutes)
        
        RF fields:
        TX      Power (W/dBm)
        VSWR    Voltage Standing Wave Ratio
        RLs/UEs/gUEs  3G/4G/5G connection counts
        Cells   1=Enabled, 0=Disabled, L=Locked, B=Barred, S=Sleep
        
        Examples:
        inv                 # Full inventory
        invh                # HW only
        invl                # Licensing only
        invr                # Refresh from node
        invx                # HW + CPRI + RF
        invxtyg             # Quick CPRI/RF graphical view
        invb                # Include BER values
        invsc 60            # SFP diagnostics for 60 seconds
        inv RRU             # Filter lines with 'RRU'
        inv !Locked         # Exclude locked units
        
        Note: First run fetches from node (slower), subsequent runs use cache unless 'r' used
        """,

    "3. COLI hardware/software info: cab[adefghlmrstxc]":
        """
        Syntax: cab[adefghlmrstxc] [| <unix-cmds>]
        Display COLI printouts: HW, SW, restarts, LEDs, CPU, errors, disk/RAM usage
        Note: Most options superceded by inv, proctemp, procload, fte commands
        
        Options (can combine: cabslxrdg, cablx, cabxs):
        h       MP/BP HW info, LED status, temperature, coreMgr (default)
        t       Same as h without temperature/TX/VSWR
        x       h + XP boards (TMA, MCPA, Fans, RU, RRU). Use xc for CSV
        s       h + programs running in all MP/BP
        r       All MP/BP restarts grouped by board (use lgg for chronological)
        a       Only abnormal MP/BP restarts
        d       Disk usage (colored if over limit)
        f       Disk and flash usage
        g       MP/BP HW errors (faulty disk/RAM)
        m       MP/BP RAM memory usage
        e       MP/BP T&E trace conditions (use fte s instead)
        l       MP/BP/SP processor load (use procload instead)
        
        Examples:
        cab                 # Default: MP/BP HW info (same as cabh)
        cabx                # HW + XP boards info
        cabxc               # HW + XP in CSV format
        cabr                # All restarts by board
        caba                # Abnormal restarts only
        cabd                # Disk usage
        cabg                # HW errors
        cabslxrdgm          # Maximum info (all options)
        cab | grep RRU      # Pipe to Unix commands
        
        CoreManager status (Fault Tolerant Core):
        Active          Active core manager board
        StandbyReady    /c mirrored, can take over anytime
        StandbyWriting  Small /c update, takeover in short while
        StandbySync-X%  Complete /c update, X% progress
        
        Note: On RCS nodes, cab/cabx Right invx, cabr/caba Right lgg
        Note: Use bor command to refresh cache if board/cell list changed
        """,

    "4. System diagnostics CPRI: sdi[cjrx]":
        """
        Syntax: sdi[cjrx]
        System diagnostics test of RBS/ENB CPRI links
        Options:
        c       CSV format
        j       Combine first 3 tables into one machine-readable CSV (for mobatch)
        r       Re-read data from node
        x       Read Radio TX/RX power and SFP from radios (slower, more complete)
        
        Table 1 - CPRI Link Test Results:
        ID      Link identifier
        RiL     RiLink MO name (ENB/MSRBS only)
        Type    E=Electrical, O=Optical, 25/49/98/103=Gb/s
        Res     OK, NOK (Not OK), OKW (OK Warning), NT (Not Tested)
        MO1-MO2 Shortened LDN of CPRI ports
        BOARD1-BOARD2  Board types on each side
        AlmIDs  Alarm IDs affecting link
        Cells   Associated cells (EUtranCell, NodeBLocalCell, etc)
        States  1=Enabled, 0=Disabled, D=Degraded, L=Locked, B=Barred, R=Reserved, S=Sleep
        Issue   Test result description and failed checks
        
        Table 2 - Alarms (if present):
        AlmID   Alarm identifier
        IDs     CPRI link IDs with this alarm
        RiLs    RiLink MOs for these links
        Status  A=Active, T=Toggling (shows count and time since last toggle)
        Alarm   Alarm description
        
        Table 3 - Issues and Recommendations (if failures):
        IDs     CPRI link IDs with this issue
        RiLs    RiLink MOs
        Issue and Recommended Actions  Detailed problem description and fixes
        
        Common issues:
        - Fiber Loss DL/UL: Excessive optical power loss
        - Fiber BER: Bit errors detected
        - Unable to read Far-end SFP data
        
        Graphical view:
        - Boxes: FieldReplaceableUnit/PlugInUnit/AuxPlugInUnit
        - Lines: CPRI connections with ID, type, bitrate, length, result
        - Colors: OK (green), NOK (red), OKW (purple), NT (blue)
        
        Examples:
        sdi                 # Run CPRI diagnostics
        sdic                # CSV format
        sdij                # Machine-readable CSV (mobatch)
        sdir                # Refresh data from node
        sdix                # Read from radios (slower)
        
        Note: Tests fiber loss, BER, SFP status, link configuration
        """,

    "5. ATM/TDM CrossConnection state: stc[p][r]":
        """
        Syntax: stc[p][r] [<Filter>] [<stateFilter>]
        Display state and configuration of Atm/Tdm CrossConnections
        Supported interfaces: CPP only
        
        Options:
        p       Check PM counters (transmittedCells/receivedCells on VclTp)
        r       Refresh data from node
        
        Arguments:
        <Filter>        Show rows matching filter
        <stateFilter>   Show MOs matching state filter
        
        AtmCrossConnection fields:
        CCId    MO id of AtmCrossConnection
        CSSPP   State (5 digits):
                1st: operationalState of CrossConnection (0=disabled, 1=enabled)
                2nd/3rd: operationalState of VclTp A/B (0=disabled, 1=enabled)
                4th/5th: PM counter status (with 'p' option, 0=no response from remote)
        VclTpA/B    MoId abbreviated: AtmPortId/VplTpId/VclTpId
        Vp/VcA/B    Actual Vpi/Vci values
        TD-A/B      Traffic descriptor MoId
        UserLabel   AtmCrossConnection userLabel
        
        TdmCrossConnection fields:
        CCId    MO id of TdmCrossConnection
        CSS     State (3 digits): operationalState of CC and Ds0Bundle A/B
        TSA/TSB Timeslot in Ds0Bundle A/B
        Ds0A/B  MoId of Ds0Bundle A/B
        UserLabel   TdmCrossConnection userLabel
        
        Examples:
        stc                 # Show all crossconnections
        stc 2051            # Filter by atmport 2051
        stc .* 0            # Show non-working crossconnections
        stcp                # Include PM counter check
        stcr                # Refresh from node
        
        Note: First run fetches from node, subsequent runs use cache unless 'r' used
        Note: With 'p' option, checks if receivedCells counter increments (default 25 seconds wait)
        """,

    "6. Device state and config: std[ar] (RNC/MGW only)":
        """
        Syntax: std[ar] [<filter>]
        Display state and configuration of devices (RNC: CC/DC/PDR, MGW: DSP/MSB)
        Supported interfaces: CPP only (RNC and MGW)
        
        Options:
        r       Refresh data from node (re-check device config)
        a       Fetch additional device usage info (WARNING: may cause module restart on old RNC SW)
        
        Argument:
        <filter>    Show only lines matching filter
        
        State codes:
        1       Unlocked enabled
        0       Unlocked disabled
        L       Locked
        I       Idle (not handling calls)
        A       Active (handling calls)
        B       Busy (fully used)
        
        RNC device types:
        CC      Call Control devices (UEs, Cells, CPU load)
        DC      Data Control devices (HsUEs, resources, GBR points)
        PDR     Packet Data Router devices (UEs, RABs, AAL5, capacity)
        
        MGW tables:
        - DSP SW and usage per MSB board (GMD status: GRA-GPB, MSB, DSPs)
        - Device status per MSB board (SwAllocation, DeviceType)
        - Device pool usage (Total, %Idle, %Busy, %Failed)
        
        Examples:
        std                 # Show all devices
        std fax             # Show fax devices (MGW)
        std pdr             # Show PDR devices (RNC)
        std prod_020            # Show devices on board prod_020
        stdr                # Refresh device config
        stda                # Show additional usage info (RNC: use with caution)
        
        Note: MGW data is cached, use 'r' to refresh (like bo, stc, stt, inv)
        Note: RNC stda may cause module restart on SW < P6.1.4/P7.0.1 (TR WRNae26272)
        """,

    "7. ATM port/channel state: stv[b][r]":
        """
        Syntax: stv[b][r] [<Filter>] [<stateFilter>]
        Display state, user, and bandwidth usage for ATM ports and channels
        Supported interfaces: CPP only
        
        Options:
        b       Get bandwidth usage for AtmPorts (requires COLI commands)
        r       Refresh data from node
        
        Arguments:
        <Filter>        Match on whole line
        <stateFilter>   Match only state field (VU)
        
        State field (VU):
        V       operationalState (1=enabled, 0=disabled, L=locked)
        U       usageState
        
        Examples:
        stv                 # Show all ATM ports/channels
        stvb ms-6-1         # Show AtmPort=MS-6-1 and all VPs/VCs with bandwidth
        stv p4500           # Show VPs/VCs using traffic descriptor with peak 4500
        stv . 0|L           # Show all ports/VPs/VCs disabled or locked
        stvr                # Refresh from node
        
        Note: First run fetches from node, subsequent runs use cache unless 'r' used
        """,

    "8. Physical port state: stt[r]":
        """
        Syntax: stt[r] [<Filter>] [<stateFilter>]
        Display state and user of Physical Ports and Ds0Bundles
        Supported interfaces: CPP only
        
        Options:
        r       Refresh data from node
        
        Arguments:
        <Filter>        Match on whole line
        <stateFilter>   Match only state field (PUI)
        
        State field (PUI):
        P       PhysicalPort/Ds0Bundle state (L=locked, 1=enabled, 0=disabled)
        U       User state (if present)
        I       Intermediate layer state (if present): IMA (user=AtmPort) or MTP2 (user=Mtp3bSl)
        
        Fields:
        CG/KLM  Circuit group and K.L.M (for channelised STM-1)
        SLC/PCM SignallingLinkCode (Mtp3bSl) or pcmSystemNr (TdmTermGrp)
        User    Layer using physical port (AtmPort, TdmTermGrp, Mtp3bSl)
                For Mtp3bSl: shows linkState, proceduralState, usageState
        
        Examples:
        stt                 # Show all physical ports
        stt ms-26-1         # Show ports matching ms-26-1
        stt . 0|L           # Show disabled or locked ports
        stt mtp3 busy       # Show mtp3 links in usageState busy
        stt mtp3 deact      # Show mtp3 links in linkState deactivated
        sttr                # Refresh from node
        
        Note: First run fetches from node, subsequent runs use cache unless 'r' used
        """,

    "9. SCTP Association state: sta[rc01] (MSRBS only)":
        """
        Syntax: sta[rc01] [<Filter>]
        Print configuration and status of SctpAssociations in MSRBS
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        r       Refresh cached data
        c       CSV format
        1       Only show SctpAssociations with state "11" (enabled)
        0       Only show SctpAssociations without state "11" (not enabled)
        
        Argument:
        <Filter>    Show lines matching filter (use ! for negative filter)
        
        State format:
        First digit:  administrativeState (1=unlocked, 0=locked)
        Second digit: operationalState (1=enabled, 0=disabled)
        
        Examples:
        sta                 # Show all SCTP associations
        sta1                # Show only enabled associations (state=11)
        sta0                # Show only non-enabled associations
        stac                # CSV format
        star                # Refresh from node
        sta S1              # Filter by S1 associations
        sta !X2             # Exclude X2 associations
        
        Note: Does not show TermPoints using IPSec
        Note: First run fetches from node, subsequent runs use cache unless 'r' used
        """,

    "10. Ethernet port state: ste[gr]":
        """
        Syntax: ste[gr] [<Filter>] [<stateFilter>]
        Display state and configuration of Ethernet Ports
        Supported interfaces: CPP only
        
        Options:
        r       Refresh data (clear cache, re-read from node)
        g       Print RSTP tree in graphical format
        
        Arguments:
        <Filter>        Match on whole line
        <stateFilter>   Match only state field (S12 or STL)
        
        State field formats:
        S12     3 characters showing various states
        STL     State/Type/Link status
        
        Examples:
        ste                 # Show all Ethernet ports
        ste !nolink         # Exclude lines with "nolink"
        ste . 0|L           # Show disabled or locked ports
        ste forwarding      # Show ports in forwarding state
        ster                # Refresh from node
        steg                # Show RSTP tree graphically
        
        Note: First run fetches from node, subsequent runs use cache unless 'r' used
        """,

    "11. IP interface state: sti[bcfopr]":
        """
        Syntax: sti[bcfopr] [<Filter>] [<stateFilter>]
        Display state and configuration of IP interfaces
        Supported interfaces: CPP only
        
        Options:
        p       Ping remote destinations (slower)
        r       Refresh data (clear cache, re-read from node)
        f       Only show IpInterface/IpAccessHost overview table
        o       Show IpAccessHost froIds in tables
        b       Only show Iub/S1/X2 signalling interfaces (RNC/RBS/ERBS)
        c       Only show Core signalling interfaces (RNC/MGW: SIGTRAN)
        
        Arguments:
        <Filter>        Match on whole line
        <stateFilter>   Match only state field (GS12MUP or GS12ISP or IRP)
        
        Tables displayed (up to 7):
        - IpInterfaces (one line per IpInterface MO)
        - IpAccessHostEt (one line per IpAccessHostEt MO)
        - IpAccessHostGpb/Spb (one line per IpAccessHostGpb/IpAccessHostSpb MO)
        - IpAccessHostPool (IpAccessHostEt in pool, RNC/MGW only)
        - IpEthPacketDataRouter (RNC38xx only)
        - M3uA (one line per M3uAssociation MO, RNC/MGW only)
        - Iub/S1/X2 (IubLink, Iub, TermPointToMMe, TermPointToENB, RNC/RBS/ERBS only)
        
        State field formats:
        GS12MUP     Various states for different MO types
        GS12ISP     State format for signalling interfaces
        IRP         State format for IP routing
        
        Examples:
        sti                 # Show all IP interfaces (all tables)
        stif                # Show only overview table
        stib                # Show only Iub/S1/X2 signalling
        stic                # Show only Core signalling (SIGTRAN)
        stip                # Ping remote destinations
        stir                # Refresh from node
        stio                # Show froIds
        sti 10.1            # Filter by IP address pattern
        sti . 0|L           # Show disabled or locked interfaces
        
        Note: First run fetches from node, subsequent runs use cache unless 'r' used
        """,

    "12. Network synchronization state: sts[c]":
        """
        Syntax: sts[c]
        Display state and configuration of Network Synchronization
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        c       CSV format
        
        Data source:
        CPP: Synchronization MO
        COM: Synchronization/Ntp/Ptp MOs and children
        
        Fields displayed:
        SystemClock     nodeSystemClock attribute (LOCKED_MODE, HOLD_OVER_MODE, etc.)
        NodeGroupRole   Provider or Receiver (if part of Node Group Sync cluster)
        Prio            syncRefPriority
        Activity        syncRefActivity (ACTIVE, INACTIVE)
        RefState        syncRefStatus (OK, FAILED)
        AdmState        administrativeState (UNLOCKED, LOCKED)
        OpState         operationalState (ENABLED, DISABLED)
        SyncReference   MO reference for sync source
        
        System clock states:
        LOCKED_MODE         Synchronized to reference
        HOLD_OVER_MODE      Lost sync, using internal oscillator
        FREE_RUNNING_MODE   No sync reference available
        
        Examples:
        sts                 # Show sync status
        stsc                # CSV format
        
        Note: Shows priority order of sync references and their current status
        """,

    "13. IubLink/AbisLink status: str[123ft] (RNC/BSC only)":
        """
        Syntax: str[123ft] [<csvfile>] [<filter-options>] [| <unix-cmds>]
        Print status of IubLinks/AbisLinks and associated Cells/Channels
        Supported interfaces: CPP only (RNC/BSC)
        
        Options (UTRAN RNC):
        1/2/3   Display level options
        f       Fast mode
        t       Transport type filter
        
        Filter options (RNC):
        -m <modules>        Only specified modules (e.g., -m 7,8,9)
        -s <subracks>       Only specified subracks (e.g., -s ms,es-1)
        -i <iublink>        Only specified IubLink (e.g., -i 9012)
        -c <cells>          Only IubLinks connected to cells (e.g., -c 90121,90131)
        -g <moGroup>        Only IubLinks in MO group (e.g., -g clusterNorth)
        -t <type>           Transport type: a=ATM, i=IP, ai=dual stack
        -r <rsite>          Only IubLinks connected to RSite (e.g., -r 9345)
        
        State codes:
        L       Locked
        0       Disabled
        1       Enabled
        
        CDMA BSC format:
        SITE    Site identifier
        C1/C2/C3    Channel states for each cell
        ABIS    AbisCommon/AbisDedicated states
        BACKHAUL    BackHaul MO id
        ATMPORTS    AtmPort MO ids
        
        UTRAN RNC format:
        One line per site showing:
        - IubLink state
        - Cell states
        - Channel states
        - Transport info
        
        Examples:
        str                 # Show all IubLinks/cells (RNC)
        str                 # Show all AbisLinks/cells (BSC)
        str -m 7,8,9        # Only modules 7, 8, 9
        str -s ms,es-1      # Only subracks ms and es-1
        str -i 9012         # Only IubLink=9012
        str -c 90121        # Only IubLinks for UtranCell=90121
        str -g clusterNorth # Only IubLinks in MO group
        str -t a            # Only ATM-based IubLinks
        str -t i            # Only IP-based IubLinks
        str -t ai           # Only dual stack IubLinks
        str -r 9345         # Only IubLinks for RSite=9345
        
        Note: Filter options speed up output by limiting scope
        """,

    "14. Cell status MSRBS/ERBS: stz[hrc01]":
        """
        Syntax: stz[hrc01] [<Filter>]
        Print configuration and status of cells in MSRBS/ERBS
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        h       Show help for DTBR and TABREMDF fields
        r       Refresh cached data
        c       CSV format
        0       Only show cells: unlocked, enabled, no alarm, no TABREMDF flags
        1       Only show cells NOT matching above (problematic cells)
        
        Argument:
        <Filter>    Show lines matching filter (use ! for negative filter)
        
        Key fields:
        LTECell/NRCell  Cell name (FDD/TDD/NIOT/NRC)
        S               Combined state (explained in printout)
        Alm             Alarm IDs from cell/sector/FRU
        TABREMDF        Cell/sector settings map (use 'h' for explanation)
        UEs             Active UEs connected to cell
        cId/nci/eci     Cell identifiers
        tac/pci/rsi     Tracking area, physical cell ID, RACH root sequence
        freqDL/UL       Cell frequency (MHz)
        dlBw/ulBw       Bandwidth (MHz)
        Band            Frequency band
        cnfP/maxP       Configured/max TX power (Watts)
        C-T/R           Configured TX/RX antennas
        U-T/R           Used TX/RX antennas
        M-T             Muted TX antennas
        Rng             Cell range (km)
        subCarrS        Subcarrier spacing (15=Low, 30=Mid, 120=High)
        Ess             Paired LTE/NR cell ID
        Fru             FRU IDs hosting cell (* = shared with external ME)
        NRCellCU        Paired NRCellCU info (state, localCellId, UEs)
        
        Examples:
        stz                 # Show all cells
        stzh                # Show with field help
        stz0                # Show only healthy cells
        stz1                # Show only problematic cells
        stzc                # CSV format
        stzr                # Refresh from node
        stz FDD             # Filter LTE FDD cells
        stz NRC             # Filter NR cells
        stz !NIOT           # Exclude NbIot cells
        
        Limitations:
        - Fields D, F, Ess, Fru not available for ERBS
        - Only LTE and NR cells supported (GSM/WCDMA planned)
        
        Note: First run fetches from node, subsequent runs use cache unless 'r' used
        """,

    "15. Health check: hc[iuzd][v]":
        """
        Syntax: hc[iuzd][v] [-r|-x <numbers>] [<hclogfile>|<hclogdir>|<hcreportdir>] [<hclogfile2>|<hclogdir2>]
        Run healthcheck report or compare healthcheck logs
        Supported interfaces: CPP, ECIM
        
        Options:
        i       Pre-install checks (1-6, plus 9,13 on RNC)
        u       Pre-upgrade checks (5-8,10-12,14-17)
        z       Post-upgrade checks (5-8,10-12,14-17, plus 9 on RNC)
        d       Diff between two HC logs/directories
        v       Verbose printout
        
        Switches:
        -r <numbers>    Only run specified checks (e.g., -r 1-3,5,7-10)
        -x <numbers>    Skip specified checks (e.g., -x 5,12-14)
        
        Checks (17 total):
        1   Disk space (All)
        2   UpgradePackages count (All)
        3   CVs count (All)
        4   Security settings (RNC)
        5   Alarm list (All)
        6   License status (All)
        7   HW status (All)
        8   HW supported by release (RNC)
        9   DB consistency (RNC/RBS/ENB)
        10  Sync status (All)
        11  NTP status (RNC/RBS/ENB)
        12  Fault Tolerant Core (RNC)
        13  File System consistency (RNC/RBS/ENB)
        14  Crash history (All)
        15  Connectivity (All)
        16  Cell status (All)
        17  Device status (RNC)
        
        Arguments:
        No arg              Generate hclogfile, parse to hcreportfile (connected to node)
        <hclogfile>         Parse existing hclogfile to hcreportfile
        <hclogdir>          Parse all hclogfiles in folder to hcreportfiles
        <hcreportdir>       Parse all hcreportfiles to common summary report
        
        Examples:
        hc                  # Full healthcheck (all 17 checks)
        hci                 # Pre-install checks
        hcu                 # Pre-upgrade checks
        hcz                 # Post-upgrade checks
        hcv                 # Verbose output
        hc -r 1-3,5         # Only run checks 1,2,3,5
        hc -x 5,12-14       # Skip checks 5,12,13,14
        hcd log1.txt log2.txt   # Compare two HC logs
        hc /path/to/hclog.txt   # Parse existing log
        hc /path/to/logdir/     # Parse all logs in directory
        
        Note: Generates hclogfile and hcreportfile with results (OK, NOT OK, OK with Warning)
        """,

    "16. Data collection for TRs/CSRs: dcg[meiabsrfkx]":
        """
        Syntax: dcg[meiabsrfkx] [-m <rophours>] [-e <eventrophours>] [-d <logdays>] [-b <boards>|all] [-r <mogroup>] [-k <nrdumps>] [-f <mofilter>] [-t <seconds>] [<logdir>]
        Fetch data for TRs/CSRs according to Data Collection Guidelines
        Supported interfaces: CPP, ECIM, YANG
        
        CPP options:
        m       Mandatory data (modump, logs, PM ROPs, CVs, COLI printouts)
        e       Emergency data (subset of mandatory, before restart)
        i       IP printouts
        a       ATM/AAL2 printouts (use -b for ATM)
        s       SS7 printouts
        x       SPAS printouts
        r       RNC specific printouts
        f       Fetch logs/ROPs/CV as zipfiles (for offline pmr/pmx/lg/dbc)
        k       MO dump (kget format) as zipfile (for offline moshell)
        
        COM options:
        m       Mandatory data (modump, logs, PM ROPs, COLI, large ESI for RCS)
        e       Emergency data (same as m but small ESI)
        f       Fetch logs/ROPs as zipfiles (for offline pmr/pmx/lg)
        k       MO dump (kget format) as zipfile (for offline moshell)
        b       Collect all backups as zipfile
        
        YANG options:
        k       MO dump (kget format) from one/multiple nodes
        m       Mandatory data (modump, DDB, ESI, PM ROPs, single-node only)
        
        Switches:
        -m <rophours>       ROP hours to collect (default: 8 hours dcge, 48 hours dcgm/dcgf)
        -e <eventrophours>  Event ROP hours (default: 2 hours dcge, 12 hours dcgm/dcgf)
        -d <logdays>        Log days to collect (default: 60 days, use h/m for hours/minutes)
        -b <boards>|all     ET boards for dcgi/dcga (default: dcga=none, dcgi=all)
        -k <nrdumps>        CPP: ENB DSP dumps count; RCS: ESI granularity (1=large, 0=small, -1=static)
        -f <mofilter>       MO filter for dump (e.g., -f !relation=)
        -t <seconds>        Max time allowed (default: 1800 seconds RBS/ENB, 3600 seconds RNC, 2700 seconds MSRBS)
        -r <mogroup>        MO group for ESI/COLI (MSRBS only)
        -c <profile>        Collector profile for DDB (YANG only, default: HelmChartValues)
        -de <ddb-enddate>   DDB end date (YANG only, format: YYYYmmdd.HHMM[TZ])
        -d1 <minusdays>     Manual DDB days/hours prior to end date (YANG only)
        -d2 <minusdays>     Periodic DDB days/hours prior to end date (YANG only)
        
        Argument:
        <logdir>    Directory for collected data (default: ~/moshell_logfiles/logs_moshell/dcg/<node>/<date>_<time>)
        
        Examples:
        dcgm                # Full mandatory data collection
        dcge                # Emergency data collection
        dcgmsr              # Mandatory + SS7 + RNC specific
        dcgf                # Fetch logs/ROPs/CV only
        dcgk                # MO dump only
        dcgm -m 24          # Mandatory with 24 hours ROPs
        dcgm -d 30          # Mandatory with 30 days logs
        dcgm -d 2 hours          # Mandatory with 2 hours logs
        dcgi -b board_00600,000700   # IP printouts for specific boards
        dcgm -k 0           # Mandatory with small ESI (COM)
        dcgm -k -1          # Mandatory with static ESI (COM)
        dcgm -f !relation=  # Mandatory excluding relation MOs
        dcgm -c MyProfile   # Mandatory with custom collector profile (YANG)
        dcgm -de 20230831.0800+0200 -d1 6 hours  # Manual DDB 6 hours before specified time (YANG)
        
        Note: Produces zipfile with UP and timestamp (local or UTC based on dcg_name_utc)
        Note: For CPP with unavailable MO layer, use: uv nocorba=1 before dcg
        """,

    "17. TR template generator: trg[idfubgs]":
        """
        Syntax: trg[idfubgs] [-e <section>] [-f <faultString>] [-s <searchString>] [-t PMDA|BBI] [<NodeIP|/path/to/dcgm.zip>]
        Generate RBS TR observation template
        Supported interfaces: CPP, ECIM
        
        Options:
        i   Interactive mode (user prompted with questions)
        u   Unpack latest PMDs and BB dumps (email sent when complete)
        s   Same as u but without email
        g   Login to external equipment and fetch versions/logs
        
        Switches:
        -e <no|all|1|2|3|1,2,3>  Exclude comments (default: -e 2)
        -f <faultString>          Search for specific fault/PMD
        -s <searchString>         Search known fault in MHWEB (max 10 results)
        -t PMDA|BBI               Crash dump unpack tool (default: BBI)
        
        Arguments:
        No arg              Generate from current moshell session
        <NodeIP>            Generate from node with specified IP
        /path/to/dcgm.zip   Generate from dcgm.zip file
        
        Examples:
        trg                         # Generate from current session
        trgi                        # Interactive mode
        trg 10.1.1.1                # Generate from node IP
        trg /path/to/dcgm.zip       # Generate from dcgm file
        trg -f pmd_name             # Search specific PMD
        trg -s ulmacce_drxupdate    # Search known fault
        trgu                        # Unpack PMDs/BB dumps with email
        trgs                        # Unpack without email
        
        Note: PMDA requires Ericsson Corporate Network access with CSDP server credentials
        """,

    "18. Parameter audit/MO comparison: diff[admoixrq]/ldiff[admoixrq]":
        """
        Syntax: diff[admoixrq]/ldiff[admoixrq] <moGroup>|<moFilter>|<proxy>|<modumpFile>|<modumpDir> [<referenceFile>|<modumpFile2>|default] [<outputDir>]
        Compare MO dumps, audit parameters, or compare MOs side-by-side
        Supported interfaces: CPP, ECIM, YANG
        
        Syntax 1 - Compare 2-3 MOs side by side:
        diff[o] <proxy1> <proxy2> [<proxy3>]
        o   Exclude readOnly attributes
        
        Syntax 2 - Check required MO list:
        diffq <requiredMOListFile>
        Verify if MOs from file exist in node
        
        Syntax 3 - MO dump comparison/audit:
        Options:
        a   Show MOs/attributes in reference but not in node/dump
        d   Compare against MOM default values
        m   Compare against reference file, use MOM defaults for missing params
        o   Show only config parameter differences (exclude readOnly)
        ox  Same as o with attribute name differences table
        i   Audit EricssonOnly parameters (MSRBS Gen2 only)
        im  Audit EricssonOnly parameters against defaults
        r   Show out-of-range values, unsupported chars, empty non-nillable
        
        Filter variables:
        diffo_exclude_attributes    Exclude attributes from dump comparison
        diffm_exclude_moclasses     Exclude MO classes from MOM default comparison
        diffm_exclude_attributes    Exclude attributes from MOM default comparison
        diffm_exclude_structs       Exclude structs from MOM default comparison
        
        Examples:
        diff 4 32 17                    # Compare 3 MOs side by side
        diffo 4 32                      # Compare 2 MOs, exclude readOnly
        diffq required_mos.txt          # Check if required MOs exist
        diff dump1.zip dump2.zip        # Compare two dumps
        diffo dump1.zip dump2.zip       # Compare config params only
        diffd cell                      # Compare cells against MOM defaults
        diffm cell ref.txt              # Compare against reference + MOM defaults
        diffa cell ref.txt              # Show missing MOs/attributes
        diffr cell                      # Show out-of-range values
        
        Note: Default comparison uses recommended values from moshell/commonjars/pm/PARAM* files
        """,

    "19. System Constants audit: diffs (MSRBS only)":
        """
        Syntax: diffs <scRefFile>|<modumpFile>
        Audit or compare System Constants
        Supported interfaces: CPP, ECIM (MSRBS only)
        
        Arguments:
        <scRefFile>     Reference file with default/recommended SC values (from w2f command)
        <modumpFile>    Path to modump.zip (dcgk) or dcgm.zip (dcgm)
        
        Behavior:
        Compares current system constant settings (via scg command) against:
        - SystemConstant reference file for current UP (generated by w2f)
        - SystemConstants stored in offline dump (dcgk or dcgm)
        
        Examples:
        diffs sc_ref.txt            # Compare against reference file
        diffs modump.zip            # Compare against offline dump
        diffs dcgm.zip              # Compare against dcgm dump
        
        Note: Reference file must be generated by w2f command for the current UpgradePackage
        """,

    "20. Generate reference files: w2f (MSRBS only, Ericsson PDU only)":
        """
        Syntax: w2f <UP>
        Generate MO parameter and System Constant reference files for MSRBS UP
        Supported interfaces: CPP, ECIM (MSRBS only, Ericsson PDU personnel only)
        
        Argument:
        <UP>    Product number and revision of MSRBS UP (e.g., CXP9024418/12_R81C57)
        
        Output files:
        1. MOM parameter reference file (stored in $refmomfile variable)
           - Recommended MOM parameter values for LTE and NR
           - Used with diff command
           - Similar to moshell/commonjars/pm/PARAM_MSRBS_<release>.txt
           - Can be generated for any UP, not just major releases
        
        2. System Constant reference file (stored in $refscfile variable)
           - Recommended System Constant settings for LTE and NR
           - Used with diffs command
        
        Examples:
        w2f CXP9024418/12_R81C57        # Generate reference files for specific UP
        
        Note: For Ericsson PDU personnel only
        """,

    "21. UE registry/context: ueregprint/uer[dtisp] (RNC only)":
        """
        Syntax: ueregprint/uer[dtisp][v] [-m <mod>|-i <imsi>|-u <ueref>|-n <maxUes>|-c <utrancell>|-r <iublink>] [<attribute-filter>[=<value>]|all]
        Print UE registry or context data for active calls
        Supported interfaces: CPP (RNC only)
        
        Commands:
        ueregprint  Run COLI ueregprint on all RANAP boards (no board specification needed)
        uer         Print UE contexts from module MPs with call details
        
        Options:
        s   Show traffic summary tables (default: summary only without filters)
        d   Print drift UEs
        i   Print UEs with IMSI only
        t   Print UEs with TMSI or IMEI only
        p   Skip PDR device check (faster)
        v   Print UE context attributes vertically (with attribute-filter)
        
        Filter switches:
        -m <mod>        Show calls in specific module(s) (e.g., -m 1,8)
        -i <imsi>       Show calls matching IMSI filter (e.g., -i 3014235)
        -u <ueref>      Show calls for specific UE ref (e.g., -u 4728)
        -n <maxUes>     Show maximum number of calls (e.g., -n 50)
        -c <utrancell>  Show calls in specific UtranCell(s) (regex on RNC>=P6)
        -r <iublink>    Show calls in specific IubLink(s) (regex on RNC>=P6)
        
        Attribute filter:
        Empty           Print default tables (IMSI, CTXT, cells, devices, etc.)
        all             Print all UeContext data
        <regex>         Print attributes matching regex
        <attr>=<value>  Print only UEs with matching attribute value
        
        Examples:
        ueregprint sum              # Summary on all RANAP boards
        ueregprint all              # All UE data on all RANAP boards
        uer                         # All UEs with default tables
        uers                        # Summary tables only
        uer -n 25                   # Show 25 UEs only
        uer -i prod_001                 # UEs with IMSI matching prod_001
        uer -m 8                    # UEs in module 8
        uer -m 8,9,10               # UEs in modules 8, 9, 10
        uer -r iub-17               # UEs in IubLink iub-17
        uer -c iub-17-1             # UEs in UtranCell iub-17-1
        uer -r iub.*1$              # UEs in IubLinks matching regex (RNC>=P6)
        uer all                     # All UeContext data for all UEs
        uer sccpConnId=6            # UEs with sccpConnId=6
        
        Note: Uses COLI commands ueregprint, drh_trbr rab, printUeCtxt (no RRT commands)
        """,

    "22. Cell resource consumption: ced[hpsgr] (RNC only)":
        """
        Syntax: ced[hpsgr] [-m <module(s)>|-c <utrancell>|-r <iublink>|-s <rsite>] [| <unix-cmds>]
        Print cell resource consumption, RBS HW, features, and coordinates
        Supported interfaces: CPP (RNC only)
        
        Commands:
        ced     Air interface resource consumption per UtranCell (COLI: celldata)
        cedh    CE consumption and RadioLinks/UEs per IubLink (COLI: hwm)
        cedhp   Same as cedh but CE usage in percentage
        cedg    State and geographical coordinates per UtranCell (from MO data)
        ceds    State and supported features per UtranCell (from MO data)
        
        Options:
        r       Clear cache and fetch latest values from node
        
        Filter switches:
        -m <module(s)>  Only specific RncModules (e.g., -m 8 or -m 1,2,3)
        -c <utrancell>  Only specific UtranCells (e.g., -c cell304A, case insensitive)
        -r <iublink>    Only specific IubLinks (e.g., -r iub_304, case insensitive)
        -s <rsite>      Only specific RSites (e.g., -s iub-304-305-306, case insensitive)
        
        Examples:
        ced                         # All cells resource consumption
        ced | grep 0019sp0          # Cells on CC device board_01900/sp0
        ced | sort -k 5             # Cell data sorted by 5th field
        cedh -m 8,9,10              # CE usage for modules 8, 9, 10
        ced -r iub_304              # Cell data for IubLink=Iub_304
        cedh -c cell304a            # CE usage for site with cell304A
        cedg -c cell40              # Coordinates for cells matching cell40
        ceds -r iub_56              # Features for cells in iub_56
        cedr -m 8                   # Refresh cache for module 8
        
        Note: Output can be piped to Unix commands (grep, sort, etc.)
        """,

    "23. Alarm list: al[atkcg][uz]":
        """
        Syntax: al[atkcg][uz] [-tz <hrs>] [-a|-u <alarm-id>] [| <unix-cmds>]
        Print active alarms, acknowledge/unacknowledge alarms
        Supported interfaces: CPP, ECIM, YANG
        
        Display options:
        al      Overview format (4 fields per alarm)
        ala     Overview + full detailed list underneath
        alt     Overview + time field, sorted chronologically
        alk     Overview split: unacknowledged + acknowledged (CPP only)
        alc     CSV format with all fields
        alg     Overview + save MOs with alarms to al_group
        
        Action options:
        u       Unacknowledge alarm (use with -u <alarm-id>)
        z       Acknowledge alarm (use with -a <alarm-id>)
        
        Switches:
        -tz <hrs>       Timezone offset in hours
        -a <alarm-id>   Acknowledge specific alarm (with z option)
        -u <alarm-id>   Unacknowledge specific alarm (with u option)
        
        Examples:
        al                      # Active alarms overview
        ala                     # Overview + detailed list
        alt                     # Overview with time, chronological
        alk                     # Split by ack status (CPP)
        alc                     # CSV format
        alg                     # Overview + save to al_group
        al | grep Critical      # Filter critical alarms
        alz -a 12345            # Acknowledge alarm 12345
        alu -u 12345            # Unacknowledge alarm 12345
        alt -tz 8               # Show with +8 hours timezone
        
        Note: Output can be piped to Unix commands for filtering
        """,

    "24. Find faulty antenna: mfa[grcpln]":
        """
        Syntax: mfa[grcpln] [-m <hrs>]
        Find faulty antenna for LTE/NR cells using PM counters
        Supported interfaces: CPP, ECIM, YANG
        
        Prerequisite:
        PM counters must be active in Scanner/PmJob:
        - SectorCarrier::pmBranchDeltaSinrDistrX (LTE)
        - NRSectorCarrier::pmRadioBranchDeltaSinrXDistr (NR)
        
        Options:
        g   Generate Excel graphs for pmBranchDeltaSinrDistrX counters
        r   Refresh cached data from node
        c   Display in CSV format
        p   Skip antenna polarization check (no Pol column)
        l   Show only LTE table
        n   Show only NR table
        
        Switch:
        -m <hrs>    Number of ROP hours to include (default: 1 hour)
        
        Examples:
        mfa                 # Check last 1 hour of ROP data
        mfac                # CSV format, last 1 hour
        mfar -m 3           # Refresh data, last 3 hours
        mfag                # Generate Excel graph
        mfal                # LTE table only
        mfan                # NR table only
        mfa -m 24           # Check last 24 hours
        
        Limitations:
        - Not supported on AAS (AIR16xx, AIR32xx, AIR64xx)
        - Not supported on IRU/DOT, LPRU
        
        Note: Refer to RAN CPI "Antenna System Monitoring" and ENIQ CPI "Find Faulty Antenna"
        """,

    "25. Radio carrier list: mfc[rc] [<Filter>]":
        """
        Syntax: mfc[rc] [<Filter>]
        Radio carrier list and cell mapping for MSRBS/ERBS
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        r   Refresh locally cached data
        c   Display in CSV format
        
        Argument:
        <Filter>    Show lines matching filter (use ! for negative filter)
        
        Examples:
        mfc                 # All radio carriers
        mfc ,ul             # UL carriers only
        mfcc !tdd           # All except TDD, CSV format
        mfc BXP_5.*ul       # Carriers on BXP_5 with UL direction
        
        Output fields:
        LNH         Radio unit link handler
        BOARD       Radio HW type (* = shared with external ManagedElement)
        RF          RF port on radio
        carrierId   Carrier ID from carrierListHandler
        devId       Device ID from carrierListHandler
        clId        Client ID from carrierListHandler
        ETB         Enable/TR/BDconf (1=enabled/setup, 0=disabled/released)
        carrierType Carrier type
        FreqMHz     Carrier frequency
        Band        Carrier band
        Pwr         Carrier power
        fBList      Filter branch ID list
        Cell        LTE/NR cells served (disabled/locked cells in brackets with status)
        
        Limitations:
        - Cell mapping not supported for ERBS
        - Cell mapping not yet supported for GSM/WCDMA
        - No mapping to cells in other nodes (shared radio)
        
        Note: Based on COLI command "lh ru carrierListHandler print"
        """,

    "26. RBS HW checks: mfh":
        """
        Syntax: mfh
        RBS hardware checks
        Supported interfaces: CPP, ECIM
        
        Current checks:
        - BB temperature alarm root cause analysis (BB6648 only)
        
        Examples:
        mfh                 # Run HW checks
        mfh help            # Show detailed verdict descriptions
        
        Note: Type "mfh help" for information about different verdicts
        """,

    "27. Uplink interference: mfi[trcg] [-m <hrs>] [-a] [<filter>]":
        """
        Syntax: mfi[trcg] [-m <hrs>] [-a] [<filter>]
        Display uplink interference per branch on LTE cells
        Supported interfaces: CPP, ECIM
        
        Prerequisite:
        - Counters pmRadioRecInterferencePwr and pmRadioRecInterferencePwrPucch in PM profile
        - Feature CXC4011820 operational with PmUlInterferenceReport MOs defined
        
        Options:
        t   Use real-time counter values via pget (default: last ROP file)
        r   Refresh locally cached data
        c   Display in CSV format
        g   Generate Excel graphs (UplinkInterference and delta trend per RF port)
        
        Switches:
        -m <hrs>    Number of ROP hours to include (default: 15 minutes)
        -a          Print average values for entire measurement period
        
        Argument:
        <filter>    Show lines matching filter (use ! for negative filter)
        
        Examples:
        mfi                 # Latest ROP
        mfit                # Real-time ongoing ROP
        mfi -m 3            # Last 3 hours, values per ROP
        mfi -m 3 -a         # Last 3 hours, average values
        mfi rru-1           # Filter lines matching "rru-1"
        mfig -m 24          # Last 24 hours with Excel graphs
        
        Output fields:
        TIMESTAMP   Measurement date/time
        CELL        EUtranCellFDD or EUtranCellTDD
        SC          SectorCarrier
        FRU         FieldReplaceableUnit/AuxPlugInUnit MO (RU/RRU)
        BOARD       Board type of RU/RRU
        PUSCH       Interference on PUSCH channel (Int_RadioRecInterferencePwr)
        PUCCH       Interference on PUCCH channel (Int_RadioRecInterferencePucchPwr)
        A-H         Interference in dBm per RF port (Int_RadioRecInterferencePwrBr_xxx)
        DELTA       Difference between highest and lowest interference
        dA-dH       Difference from port with lowest interference
        
        Note: Refer to RAN CPI "Uplink Interference Reporting"
        """,

    "28. Return loss frequency sweep: mfs[hvgrc] [<rfports>] [<samplingstep>]":
        """
        Syntax: mfs[hvgrc] [<rfports>] [<samplingstep>]
        Return loss (VSWR) frequency sweep on RF ports
        Supported interfaces: CPP, ECIM
        
        Options:
        h   Simplified printout (show VSWR/RL value only, not frequency)
        v   Show VSWR values instead of ReturnLoss
        g   Generate Excel graph of VSWR/ReturnLoss across RF frequency band
        r   Refresh locally cached data
        c   Display in CSV format
        
        Arguments (both optional):
        <rfports>       RF port MOs to sweep (e.g., "rfport=a" or "rru-1.*rfport=a")
                        Default: all RF ports
        <samplingstep>  Sampling step in kHz (e.g., 5000)
                        Default: 1000 (1 MHz)
        
        Examples:
        mfs                     # All RF ports, 1 MHz step
        mfsh                    # Simplified printout
        mfsv                    # Show VSWR values
        mfsg                    # Generate Excel graph
        mfs rfport=a            # Only RF port A
        mfs rru-1.*rfport=a     # RF port A on rru-1
        mfs rfport=a 5000       # RF port A, 5 MHz step
        
        Output fields:
        FRU         FRU or AuxPiu MO name
        RF          RfPort
        gId         GlobalId from CarrierBranch measurementInfo
        RAT         RatType from CarrierBranch
        Freq        Frequency in MHz from CarrierBranch
        BW          Bandwidth in MHz from CarrierBranch
        RL (Freq)   ReturnLoss values in dB per sample with frequencies in MHz
        VSWR (Freq) VSWR values per sample with frequencies in MHz
        
        Note: -1 values indicate measurement not available
        """,

    "29. Trace profile handling: mft[adshy] [-c <cellId>] [-u <ues>] [-t <timeout>] [-n] [-d <duration>] [-i <interval>] [-o <outputfile>] <Profile(s)>":
        """
        Syntax: mft[adshy] [-c <cellId>] [-u <ues>] [-t <timeout>] [-n] [-d <duration>] [-i <interval>] [-o <outputfile>] <Profile(s)>
        Activate/disable trace profiles, PM counter profiles, or MTD counter profiles
        Supported interfaces: CPP, ECIM
        
        Options:
        (none)  Reset traces to default and activate profile(s) / Run MTD counter profile
        d       Disable trace profile(s) / Reset MTD counters
        a       Append trace profile(s) to existing conditions
        s       Save trace conditions to survive board restart
        h       Show profile(s) help text
        y       Don't prompt for confirmation
        
        TraceProfile parameters (LTE only):
        -c <cellId>     Cell ID for /lrat/ue -cellid (default: -allCell)
        -u <ues>        Max UEs per cell 1-8 for /lrat/ue (default: -allUe)
        -t <timeout>    Timeout in minutes for /lrat/ue (default: 120)
        -n              Add -traceNewUes to /lrat/ue (trace only newly setup UEs)
        
        MTD counter parameters:
        -d <duration>   Total duration in seconds (default: 60)
        -i <interval>   Wait interval between loops in seconds (default: 10)
        -o <outputfile> Output file path (default: $tempdir/mtdcounters.log)
        
        Profiles:
        0   Reset all traces to default
        1   LTE_VOLTE_RET_BASIC
        2   LTE_VOLTE_RET_OPT
        3   Common_CAT_NC_MemoryCrash
        4   Common_CAT_CRA_MemoryCrash
        5   Common_CAT_IC_MemoryCrash
        6   Common_FM_ServiceDegraded_Alarm
        7   Common_FM_NoConnection_APCAlarm
        8   Common_FM_NoConnection_FRUAlarm
        9   Common_FM_InconsistentConfiguration_Alarm
        10  LTE_Random_Access_Counters (PM)
        11  LTE/NR MTD counters (reset/read)
        12  LTE_L3_Basic_Traces
        13  EN-DC_Setup_Traces
        14  LTE+NR Packet_Loss_Traces
        15  LTE+NR_CA_Band_Selection_Traces
        16  LTE+NR_CA_Throughput_DL_Traces
        17  LTE+NR_CA_Throughput_UL_Traces
        18  NR_BLER_DL_Traces
        19  NR_BLER_UL_Traces
        20  ESS Alarm_Traces
        21  Intra-Frequency gNB HO_Traces
        
        Examples:
        mft 0                           # Reset traces to default
        mft 1                           # Reset and activate profile 1
        mfts 3-5                        # Reset, activate and save profiles 3,4,5
        mfta 1,6-8                      # Append profiles 1,6,7,8 (no reset)
        mftds 1,3-5,9                   # Disable profiles 1,3,4,5,9 and save
        mft 1 -c 3 -u 8 -t 60           # Profile 1 with cellId=3, maxUe=8, timeout=60min
        mfth 1-2                        # Show help for profiles 1 and 2
        mftdy 11                        # Reset MTD counters
        mfty 11                         # Collect MTD for 60 seconds, 10 seconds interval
        mfty 11 -d 300 -i 30 -o $logdir/mtd.log  # Collect MTD for 300 seconds, 30 seconds interval
        """,

    "30. Target monitor: mon[?][d][u][c][f][s][t][k][a][x][e][v][z][4][6][-]":
        """
        Syntax: mon[?][d][u][c][f][s][t][k][a][x][e][v][z][4][6][-] [<board(s)|<boardGroup(s)>|<@XBM>] [</path/to/logfile>]
        Start/stop/check CPP target monitor or Linux monitor session
        Supported interfaces: CPP, ECIM, YANG
        
        === SINGLE BOARD MONITOR (monx) ===
        Syntax: monx <linkhandler> [<logfile>] [<nr_lines_buffer>]
        Trace streaming from board via repeated "te log read" (no streaming ports needed)
        Works on RU/XMU/PIMCU connected to DUS Gen2
        
        Example:
        monx BXP_2048 /path/to/logfile.txt 10
        # Trace from BXP_2048, display on terminal and write to file in blocks of 10 lines
        
        === TCP MONITOR FOR LINUX NODES (EvoC8300, MSRBS) ===
        Uses lttng-relayd (server) and babeltrace/babelwrap (client)
        TCP ports: 5342 (control), 5343 (data), auto-select if occupied
        Flush interval: 1 second (EvoC8300), 2 seconds (MSRBS)
        Buffer size: 4 x 4 MB (EvoC8300), 4 x 1 MB (MSRBS)
        
        User variables:
        lttng_dest              Destination workstation IP (default: current workstation)
        lttng_port              Starting TCP port (default: 5342)
        lttng_range             Port range (default: up to 6342)
        lttng_flush_cpp/rcs     Flush interval in microseconds
        lttng_buff_cpp/rcs      Buffer size in MB
        lttng_tracefilesize_rcs/cpp     Tracefile size for rotation
        lttng_tracefilecount_rcs/cpp    Tracefile count for rotation
        lttng_duration          Auto-shutdown after hours (0=manual, default: 0)
        lttng_localhost         Connect to localhost if firewall blocks (0/1)
        
        Options:
        mon?            List trace streaming sessions on node
        mon[s] [<boards>|<boardgroup>]  Start session (s=save, survives restart)
        mont[s] [<boards>|<boardgroup>] Start in tunnel mode (s=save)
        monk            Kill lttng-relayd and ssh port forwarding on workstation
        mon[s]-         Kill all lttng sessions on node (s=also disable saved)
        mon[s]k-        Combined monk and mon[s]-
        mona[s]         Start streaming to ramdisk (Evo8300 only, s=save)
        monz            Zip CTF trace files
        monc            Clean files/folders for MSRBS trace streaming
        monv            Validate CTF trace files, check discarded traces (after mon-)
        mon4/mon6       Force IPv4/IPv6 regardless of O&M connection type
        
        Examples:
        mon                 # Start on core MPs only
        mons coremp         # Start on core MPs, save session
        mont mp             # Start in tunnel mode on mp boards
        mon?                # List active sessions
        monk                # Kill lttng-relayd on workstation
        mon-                # Stop all sessions
        mons-               # Stop and disable saved sessions
        monsk-              # Kill workstation processes and node sessions
        monas mp            # Stream to ramdisk (Evo8300)
        monz                # Zip trace files
        monc                # Clean trace files/folders
        monv                # Validate trace files
        
        === UDP MONITOR FOR MSRBS (HiCap) ===
        For baseband traces (MP traces use TCP monitor)
        Uses router (server) and viewer/capture/ltng-decoder (client)
        
        User variables:
        bbte_router         Router workstation IP (default: current workstation)
        bbte_buffer_rate    Buffered mode bitrate kb/s (default: 200000, 0=disable)
        bbte_port           UDP port (default: 33079)
        bbte_dscp           DSCP value (default: 0)
        bbte_mode           Mode (default: normal)
        bbte_dir            Folder for .pcap/.stats files (default: $logdir/sessionlog)
        bbte_capture_duration   Duration parameter for capture (e.g., "10 seconds")
        bbte_capture_size       Size parameter for capture (e.g., "260M")
        bbte_capture_rotate     Rotate count for capture (e.g., "2")
        
        Options:
        monu[c]         Start HiCap on O&M interface (c=connectivity test first)
        monut           Start HiCap on Traffic interface
        monu[k][f]-     Stop HiCap (k=kill router, kf=force kill other user router)
        monu?           Check if buffered mode active
        monus/monue     Start streaming in silent mode (monus), start export (monue)
        monuz           Gzip pcap trace files
        monc            Clean files/folders for MSRBS trace streaming
        
        Arguments:
        <boardGroup(s)>|<@XBM>  Board group (mp, ru) or XBM (@N, @L)
        /path/to/logfile        Path to .pcap (capture) or .log (ltng-decoder) file
        
        Examples:
        monu                # Start HiCap on O&M interface
        monuc               # Start with connectivity test
        monut               # Start on Traffic interface
        monu mp /path/to/trace.pcap     # Stream to pcap file
        monu ru /path/to/trace.log      # Stream to log file with ltng-decoder
        monu?               # Check buffered mode status
        monuk-              # Stop and kill router
        monukf-             # Stop and force kill router
        monuz               # Gzip pcap files
        
        === CPP (OSE) NODES OPTIONS ===
        TCP Mode (one session per board, must run mon before each client start):
        mon[s] [<boards>]   Start TCP monitor (s=save, survives restart)
        
        UDP Mode (unlimited sessions, no need to rerun if handle open):
        monu[s] [<boards>]  Start with router/viewer or router/capture (s=save)
        monuk[f]            Kill router on workstation (f=force, other user router)
        
        Dispatcher Mode:
        mond [<boards>]     Start with dispatcher/monitor (assumes dispatcher running)
        
        Disk/Ramdisk Mode:
        monf[s] [<boards>]  Start DISK mode, save to node hard disk (s=save)
        mona[s] [<boards>]  Start RAMDISK mode (CBM3 LTE only: DUS, mRBS, ODS41, s=save)
        
        TLS Mode:
        mont[s] [<boards>]  Start in TLS encrypted mode (s=save)
        
        Common:
        mon?                Print monitor status and monitored boards
        mon[s]-             Close all handles (s=also disable saved sessions)
        
        Examples:
        mon board1 board2           # TCP mode to boards
        mons coremp                 # TCP mode to coremp, save session
        monu mod tu                 # UDP mode with router/viewer to mod, tu boards
        monu board1 $logdir/board01.pcap    # UDP with router/capture to file
        mond mod tu                 # Dispatcher mode to mod, tu boards
        monf mp et                  # DISK mode for mp, et boards
        monas mp                    # RAMDISK mode on mp, save session
        monts mp                    # TLS mode on mp, save session
        mon-                        # Close all sessions
        mons-                       # Close and remove saved sessions
        mon?                        # Print monitor status
        
        === MONITOR CLIENT ===
        Client command stored in $moncommand variable
        Run in separate window or from moshell:
        l $moncommand                       # Foreground
        l $moncommand > $logdir/mylog &     # Background (PID in $background_pid)
        
        === NOTES ===
        - CPP target monitor: Type "tm" from moshell or see doc 6/15518-CRX10201/1
        - Linux trace monitor: Type "ts" from moshell
        - mont only works if TCP port 22 accessible (not on commercial MSRBS)
        - UDP router: Set udp_router variable for different workstation
        - Dispatcher: Only supported with /app/monitor/0/bin installation
        """,

    "25. Execute Unix commands: !/l":
        """
        Syntax: !/l <unix-command>
        Execute Unix command on PC/workstation
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        !   Execute Unix command (never logged)
        l   Execute Unix command (logged if l+ active)
        
        Common aliases:
        lpwd    Show current working directory (l pwd)
        lcd     Change working directory (l cd)
        
        Examples:
        l pwd                       # Show current directory
        lpwd                        # Same as above (alias)
        l cd scripts/rbs3           # Change directory
        lcd scripts/rbs3            # Same as above (alias)
        ! less define_sectors.mo    # View file
        ! vi define_sectors.mo      # Edit file
        ! ls -la                    # List files
        ! grep error logfile.txt    # Search in file
        
        Note: Commands with ! are never logged, commands with l are logged if l+ is active
        """,

    "26. Logfile management: l+[m][m][s][o]/l-[s]/l?":
        """
        Syntax: l+[m][m][s][o][c][p]/l-[s]/l? [<logfile>]
        Open/close moshell logfiles
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        l+      Start logging (default: $logdir/logs_moshell/sessionlog/<DATE>-<TIME>_<NODE>.log)
        l-      Close current logfile
        l?      Check if logging is active
        
        Options:
        m       Mute: only commands on screen, all output in logfile
        mm      Extra mute: nothing on screen, all output in logfile
        s       Suppress open/close messages in logfile
        o       Overwrite logfile (default: append)
        c       Log commands only, not printouts
        p       Log printouts only, not commands
        
        Examples:
        l+                      # Start logging to default file
        l+ mylog.txt            # Start logging to mylog.txt
        l+m                     # Mute printouts on screen
        l+mm                    # Mute all on screen
        l+o mylog.txt           # Overwrite mylog.txt
        l+c                     # Log commands only
        l+p                     # Log printouts only
        l-                      # Close current logfile
        l?                      # Check logging status
        
        Note: Multiple logfiles can be open, only one active at a time
        Note: Closing a logfile resumes logging in previous one
        """,

    "27. DB consistency check: dbcv[r]":
        """
        Syntax: dbcv[r]
        Check DB consistency on CV db.dat files stored on node
        Supported interfaces: CPP only
        
        Options:
        r       Recheck all CVs (default: only checks CVs with unknown status)
        
        Behavior:
        - Result stored at /c/public_html/dbcv.txt on node
        - cvls and al commands read result when use_dbcv=1
        - When use_dbcv=1 and mosalarm=1: Warning alarm shows NOK CV count in al
        
        DBC status values (in cvls output):
        OK      No inconsistencies detected
        NOK     Inconsistencies with negative impact detected
        OKW     Inconsistencies found but no negative impact
        ?       DBC check not yet done (run dbcv to populate)
        
        Examples:
        dbcv                    # Check CVs with unknown status
        dbcvr                   # Recheck all CVs
        uv use_dbcv=1           # Enable DBC column in cvls
        cvls                    # View CVs with DBC status column
        al                      # View alarms including DBC warning if NOK CVs exist
        
        Note: cvls shows DBC column only when use_dbcv=1
        Note: al shows DBC warning alarm only when use_dbcv=1 and mosalarm=1
        """,

    "28. OSE/COLI commands: <ose/coli command> [|<unix-cmds>]":
        """
        Syntax: <ose/coli command> [|<unix-cmds>]
        Send COLI command to CPP node OSE shell
        Supported interfaces: CPP only
        
        Basic usage:
        ?                       List available COLI commands
        lhsh <lnh> ?            List commands for specific board
        h ose                   Show OSE syntax help
        
        Features:
        - Multiple commands: Separate with semicolon (cmd1 ; cmd2 ; cmd3)
        - Pipe to Unix: command | grep pattern
        - Fast mode: >5 commands sent via command file (controlled by fast_coli_threshold)
        
        Common commands:
        vii                     Show board info
        pwd                     Print working directory
        cd <dir>                Change directory
        ls -l <dir>             List directory
        llog                    Show logs
        lhsh <lnh>              Login to board (e.g., lhsh board_01400)
        
        SQL commands:
        sql+                    Start sqlc client
        sql select * from tables
        sql select name from tables where name like '%iur%'
        
        NCLI commands:
        ncli alarms             Active alarm list
        ncli help               List ncli commands
        ncli search . "" operationalState==0    List disabled MOs
        ncli get . userLabel    Read attribute
        ncli set . userLabel=(String)RNC11      Set attribute
        
        GSIM3/CORBEN/LOCO:
        crb st                  CORBEN status
        gsim3 lb                GSIM3 load balance
        loco ls                 LOCO list
        
        Examples:
        vii ; pwd ; llog                        # Multiple commands
        ls -l /d/loadmodules | sort -nk 3       # Pipe to Unix
        lhsh board_01400 ; te e trace1 NBAP*         # Login and trace
        lhsh board_01400 formathd /d                 # Format disk (safer syntax)
        sql select * from tables                # SQL query
        ncli search . "" operationalState==0    # Find disabled MOs
        
        Note: Use 'lhsh <lnh> <cmd>' instead of 'lhsh <lnh> ; <cmd>' for safety
        Note: For te filter/log freeze/ping commands, use semicolon after lhsh
        """,

    "29. Display llog entries: llog":
        """
        Syntax: llog [-l][-h][-c][-n <no>][<no>]
        Display or clear llog entries in the llog(s)
        Supported interfaces: CPP only
        
        Options:
        -l      Long format (detailed output)
        -h      Print help text
        -c      Clear llog after printing
        -n <no> Which entry to print
        <no>    Number of entries to print, last if -n not used
        
        Examples:
        llog                        # Display last llog entry
        llog -l                     # Display last entry in long format
        llog 10                     # Display last 10 entries
        llog -l 5                   # Display last 5 entries in long format
        llog -n 3                   # Display entry number 3
        llog -c                     # Display and clear llog
        llog -h                     # Print help
        
        Note: Useful for viewing system logs and diagnostics
        """,

    "30. Processor load/temperature: procload/proctemp":
        """
        Syntax: procload [|<unix-cmds>]
        Syntax: proctemp [|<unix-cmds>]
        Print processor load or temperature
        Supported interfaces: CPP only
        
        Commands:
        procload    Wrapper for COLI "capi tot" and "capi core all"
        proctemp    Wrapper for COLI "boardtemp all" or "temprt"
        
        Usage:
        Can be run on individual boards or board groups
        
        Examples:
        procload                        # Check load on current board
        lhsh board_01900 procload            # Check load on board board_01900
        lh mp procload                  # Check load on all mp boards
        lh all procload                 # Check load on all boards
        lh allp proctemp                # Check temperature on all boards
        
        Output format (procload):
        GPB75 example: 72.3 (76.8 68.1)
        - First number: Total processor load
        - Numbers in brackets: Individual core loads
        
        EPB1 example: 12.2 (6.2 11.9 7.1 17.0 5.5 28.0 9.4) 25.5 (3.3 29.3 36.6 24.7 26.9 28.1 29.6)
        - First number: Total load of primary processor
        - First brackets: Individual core loads of primary processor
        - Second number: Total load of secondary processor
        - Second brackets: Individual core loads of secondary processor
        Note: On EPB1, second core (ip bare metal) load cannot be shown (usually 100%)
        
        Output format (proctemp):
        Shows temperature of each sensor with alarm limit in brackets
        All values in Celsius
        Example: Sensor1: 45 (85) means 45 degrees C current, 85 degrees C alarm limit
        """,

    "31. Run COLI on board groups: lh[z][x]":
        """
        Syntax: lh[z][x] <boardGroup>|<moGroup> <OSE-command>|run <commandfile> [|<unix-cmds>]
        Run COLI commands on all boards in board group or MO group
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        z       Transfer printout in gzipped format (for large outputs)
        x       Run in reverse hunt path order (RUs furthest from DU first)
        
        Arguments:
        <boardGroup>    Board group (created by lh/bo/bp, or custom via ba)
        <moGroup>       MO group with PlugInUnit/Spm/PiuDevice MOs (created by ma/st/hget)
        <OSE-command>   Single or multiple COLI commands (separate with semicolon)
        run <file>      Run commands from file on workstation
        
        Board groups:
        bp                      List all board groups
        bp <boardGroup>         Show boards in group
        ba <group> <boards>     Create custom board group
        
        Common board groups:
        all                     All boards
        mp                      Main Processor boards
        spb                     SPB boards
        dc                      Device boards
        ru                      Radio Units
        xp                      External boards
        
        Fast mode:
        - Many commands sent via command file (controlled by fast_lh_threshold)
        - Default threshold: commands sent via file when count > fast_lh_threshold
        
        Examples:
        lh all vii                          # Board info on all boards
        lh mp te log read                   # Read TE log on MP boards
        lh all te log read | grep ERROR     # Filter errors
        lhz all ps -w                       # Process list (gzipped)
        lhx ru restart                      # Restart RUs (reverse order)
        lh group1 te log read ; llog -l     # Multiple commands
        lh spb run sp_traces.txt            # Run command file
        all vii                             # Shortcut for 'lh all vii'
        all err                             # Shortcut for 'lh all te log read | grep ERROR'
        
        Note: Type 'h ba' for custom board group creation
        Note: MO groups must contain PlugInUnit/Spm/PiuDevice MOs
        """,

    "32. Program list/restart: proglist/progkill":
        """
        Syntax: proglist [-e [<filter>]] [|<unix-cmds>]
        Syntax: progkill <string> [|<unix-cmds>]
        List or restart OSE programs on MP/BP/SP processors
        Supported interfaces: CPP only
        
        Commands:
        proglist            List programs (handle, state, number, name)
        proglist -e         List with heap and pool size
        proglist -e <str>   List with settings matching filter (e.g., stack)
        progkill <str>      Restart program matching string (number or name)
        
        Behavior:
        - proglist: Wrapper for pglist/pm_pginfo COLI commands
        - progkill: Wrapper for pgkill/pm_kill COLI commands
        - progkill on MP: Restarts individual program
        - progkill on BP/SP: Restarts entire processor
        
        Examples:
        proglist                            # List programs on central MP
        proglist -e                         # List with heap/pool info
        proglist -e stack_size$             # Show stack size for programs
        proglist | grep prod_787                # Filter by product number
        progkill java                       # Restart program matching 'java'
        progkill 2844                       # Restart program number 2844
        lhsh board_01400 proglist | grep prod_787    # List on board board_01400
        lh all proglist -e                  # List on all boards with heap/pool
        lh ommp proglist -e stack_size$     # Stack size on O&M MPs
        lh mp proglist | grep system        # Filter programs on MP boards
        lhsh board_01400 progkill 2417           # Restart program on board board_01400
        lh mp progkill aal2ap               # Restart aal2ap on all MP boards
        
        Note: Use with lh/lhsh for board groups or specific boards
        Note: progkill on BP/SP restarts entire processor, not individual program
        """,

    "33. Filtered trace/error: fte":
        """
        Syntax: fte s [all] [|<unix-cmds>]
        Syntax: fte <te-command> [<trace-groups>|all] [<string>] [|<unix-cmds>]
        Filtered trace and error command wrapper
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        fte s               Show non-default trace conditions only
        fte s all           Show all trace conditions (default and non-default)
        fte <cmd> <str>     Run te command on processes/objects matching string
        
        Common te subcommands:
        e                   Enable traces
        d                   Disable traces
        config              Enable and save traces
        default             Reset to default
        preset              Apply preset configuration
        save                Save current configuration
        
        Pattern matching:
        - Case insensitive regex matching
        - Matches against processes and trace objects
        - Use | for OR (e.g., rrc|nbap|ranap)
        - Use .* for wildcard (e.g., dsp.*meas)
        
        Examples:
        fte s                                   # Show non-default traces
        fte s all                               # Show all traces
        lh all fte s                            # Show non-default on all boards
        lh mp fte s all | grep -i ose           # Show all traces, filter by ose
        fte e all nbap                          # Enable all traces for nbap
        lhsh board_00800 fte e all dsp.*meas         # Enable dsp.*meas on board board_00800
        lh mod fte config -run bus_send bus_receive rrc|nbap|ranap
        # Enable and save bus_send/receive for rrc/nbap/ranap
        lh gcpu fte e all hspa                  # Enable hspa traces on BB processors
        
        Note: Wrapper for te or bbte COLI commands
        Note: DUS Gen2 shows **** for traces enabled in te but not ts (not in streaming)
        """,

    "34. Recursive directory listing: ftree[f][d][1]":
        """
        Syntax: ftree[f][d][1] [<lnh>/][<directory>] [|<unix-cmds>]
        Recursive listing of directory on node or workstation
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        f       Files only (useful for /c/pmd, sorted by timestamp)
        d       Subdirectories only
        1       Non-recursive (same as ls -l)
        
        Behavior:
        - Checks workstation first, then node
        - Accepts relative or absolute paths
        - No argument: lists current working directory
        - Board-specific: <lnh>/<path> (e.g., board_01900/f)
        
        Examples:
        ftree                               # List current directory
        ftree /c/loadmodules_norepl         # List node directory
        ftree /home/user/moshell            # List workstation directory
        ftree /c/loadmodules_norepl | grep xml  # Filter by xml
        ftree board_01900/f                      # List /f on board board_01900
        ftreef /c/pmd                       # List PMD files, sorted by date
        ftreed /var                         # List subdirectories only
        ftree1 /c                           # Non-recursive listing
        lh bp ftree /f                      # List /f on all bp boards
        
        Note: Use with lh for multiple boards
        """,

    "35. Clean directories/loadmodules: fclean[f|ff|a|d|e]":
        """
        Syntax: fclean[f|ff|a|d|e] [<lnh>/][<directory>] [-f <filename-filter>]
        Remove obsolete loadmodules OR recursive directory removal on node
        Supported interfaces: CPP only
        
        === DIRECTORY REMOVAL ===
        fclean <dir>            Remove all contents (not directory itself)
        fclean <dir> -f <filter>    Remove files matching filter only
        fcleana <dir>           Remove contents AND directory itself (like rm -Rf)
        fcleand <dir>           Remove all empty folders in directory
        fcleane <dir>           Empty all files (replace with empty file, STP only)
        
        Note: Options 'd' and 'e' cannot be used together
        
        Examples:
        fclean /c/pmd                       # Remove all files in /c/pmd
        fclean /c/pmd -f 0x00               # Remove files matching 0x00
        fclean /p001200/pm                  # Remove files in board local volume
        fclean board_01900/f                     # Remove files on board board_01900
        fcleand /c/loadmodules_norepl       # Remove empty folders
        fcleand /c/pmd                      # Remove empty folders in /c/pmd
        fcleane /c/logfiles                 # Empty all logfiles (STP only)
        
        === LOADMODULE CLEANUP ===
        fclean              Clean obsolete loadmodules (not in CV or UPs)
        fcleanf             Clean /f drives (keep current CV loadmodules)
        fcleanff            Remove ALL loadmodules from /f drives (force refetch)
        
        Cleaned directories:
        Central MP:
        - /c/loadmodules
        - /c/loadmodules_norepl
        - /c/java
        - /c/dsp_load_files
        - /c/fpga_load_files
        
        All MPs:
        - /d/loadmodules
        
        All BPs:
        - /f/loadmodules
        - /f/satloadmodules
        - /f/dsp_load_files
        - /f/fpga_load_files
        - /f/dp_loadmodules
        
        Behavior:
        - Removes loadmodules not in current CV (ARMAMENT/database)
        - Removes loadmodules not in any existing upgrade packages
        - Generates command file with remove commands
        - Prompts to run immediately or later
        - Respects keepLmList variable in moshell file
        
        Options:
        f       Clean /f drives, keep current CV loadmodules only
        ff      Remove ALL /f loadmodules (including current CV, force refetch)
        
        Note: fclean also cleans /f but keeps loadmodules from other UPs (less drastic)
        Note: fcleanf only keeps current CV loadmodules on /f drives
        Note: fcleanff forces device boards to refetch from /c/loadmodules
        
        Examples:
        fclean                              # Clean obsolete loadmodules
        fcleanf                             # Clean /f drives
        fcleanff                            # Remove all /f loadmodules
        """,

    "36. XB board shell commands: goxb[acib]":
        """
        Syntax: goxb[acib] [-p <advpw>] <commands> [|<unix-cmds>]
        Run shell commands in XB boards (CMXB/SCXB/SMXB)
        Supported interfaces: CPP only
        
        Usage:
        lhsh <board> goxb[acib] [-p <advpw>] <command>[;<command>;...] [|<unix-cmds>]
        lh <bdgroup> goxb[acib] [-p <advpw>] <command>[;<command>;...] [|<unix-cmds>]
        
        Options:
        a       Advanced user shell (e.g., listsw current)
        b       BCM shell (e.g., show counters)
        i       ISS/IMISH shell (e.g., show interface status)
        c       C2 shell (SMXB only, e.g., help)
        cb      C2 BCM shell (SMXB only, e.g., show counters)
        ci      C2 IMISH shell (SMXB only, e.g., show interface status)
        (none)  Basic user shell (e.g., ls /tmp)
        
        Switch:
        -p <password>   Advanced user password (not needed if default password)
        
        Examples:
        lhsh board_00300 goxba listsw current
        lhsh board_02600 goxbi show interfaces status; show mac-address-table
        lhsh board_02800 goxbi sh version
        lhsh board_02600 goxbb show counters
        lh xb goxba listsw current; find /bin -ls | grep CX
        lh cmxb goxbi show interface status; show mac-address-table
        lh smxb goxbci show apbf-access-list
        lh cmxb goxb ls /tmp
        
        Dependencies:
        - Perl script requiring IO::Tty module
        - Perl path: Set in uservariable "perl"
        - If IO::Tty not found: Uses decoder/mini_local_perl
        - Decoder path: Set in uservariable "decoder"
        - Fallback: Uses expect (path in uservariable "expect")
        
        Note: Multiple commands separated by semicolons
        Note: Works without goxb for basic user shell
        """,

    "37. File transfer: ftget[1][c]/ftput[1][c]/ftdel[1][a]/ftrun":
        """
        Syntax: ftget[1][c] [<options>] <remotefile/dir>[/*] [<localfile/dir>]
        Syntax: ftput[1][c] [<options>] <localfile/dir>[/*] [<remotefile/dir>]
        Syntax: ftdel[1][a] [<options>] <remotefile/dir>
        Syntax: ftrun <commandfile>
        Transfer files/directories to/from node using ftp/sftp
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        c       Conditional: do not overwrite existing files
        a       Delete directory itself (ftdel only, default: contents only)
        1       Non-recursive: only files directly under folder
        
        Switches:
        -f <regex>      Filter files by regex (use ! for negative filter)
        -s <yyyymmdd[.hhmm]>    Start date/time
        -e <yyyymmdd[.hhmm]>    End date/time
        -m <time>       Time backward (e.g., 10 days, 2 hours, 30 minutes)
        -p <time>       Time forward (e.g., 10 days, 2 hours, 30 minutes)
        
        Special syntax:
        <source>/*              Transfer contents without creating source folder
        <lnh>!/<path>           Transfer from local volume on specific board
        
        Examples:
        ftget /c/logfiles                   # Fetch folder to current dir
        ftget /c/logfiles /home/user        # Fetch to specific dir
        ftputc /home/user/cv-10 /d/cv       # Put folder, do not overwrite
        ftget -f A.*xml.gz -m 3 hours /c/pm_data # Fetch files from last 3 hours
        ftget -f !(.xml.gz|.bin)$ /c /home/backup   # Exclude xml.gz and bin
        ftget /c/loadmodules -f (xml|jar)$  # Fetch xml or jar files
        ftdel /c/pm_data -f .tmp$ -m 900 -p 870     # Delete old tmp files
        ftput /home/backup/* /d/loadmodules # Transfer contents without backup folder
        ftget board_00900!/d/systemfiles /home/user      # Fetch from board local volume
        ftrun commands.txt                  # Run command file (faster)
        
        Note: Use ftrun for multiple commands (runs in single ftp/sftp session)
        Note: Set uv ftp_preserveprops to preserve timestamps/permissions (1=get, 2=put, 3=both)
        """,

    "38. HTTP/HTTPS download: htget":
        """
        Syntax: htget <remotefile> [<localfile/localdir>]
        Download files using HTTP or HTTPS
        Supported interfaces: CPP, ECIM, YANG
        
        Behavior:
        - Protocol: Controlled by uv secure_http (0=http, 1=https)
        - No IP: Fetch from current node
        - With IP: Fetch from specified server
        - Optional: http:// or https:// prefix
        - Optional: Port specification <ip>:<port>
        
        Examples:
        htget /cello/oe/xml/rnc_node_mim.xml
        # Download to ./rnc_node_mim.xml
        
        htget 10.1.128.17/cello/oe/xml/rnc_node_mim.xml ~/rnc_mom.xml
        # Download from IP to ~/rnc_mom.xml
        
        htget http://10.1.128.17/cello/oe/xml/rnc_node_mim.xml /home/user
        # Download to /home/user/rnc_node_mim.xml
        
        htget http://10.68.110.44:8080/em/index.html
        # Download with custom port
        
        htget https://10.68.110.44:443/em/index.html
        # Download via HTTPS with port 443
        
        Note: Protocol determined by secure_http variable (0=http, 1=https)
        """,

    "39. Command history: hi/!<commandNr>":
        """
        Syntax: hi [<commandFilter>]
        Syntax: !<commandNr>
        Print and rerun command history from current session
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        hi                  Show all command history
        hi <filter>         Show commands matching filter pattern
        !<commandNr>        Rerun command by number
        
        Examples:
        hi                  # Show all history
        hi get              # Show commands matching 'get'
        !2                  # Rerun command number 2
        
        Example output:
        1 lt e1
        2 st all dis
        3 get 4 oper
        """,

    "40. Command timing: time[m][t]":
        """
        Syntax: time[m][t] <command>|<logfile>
        Measure time taken by command or commands in logfile
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        m       Display duration in milliseconds (command only)
        t       Store duration in hashtable $durationtable
        
        Arguments:
        <command>       Execute command and measure duration
        <logfile>       Parse logfile and show duration of each command
        
        Variables:
        $duration           Duration of last command (seconds)
        $durationtable      Hashtable of durations (with t option)
        
        Examples:
        time get all                        # Measure get all command
        timem get all                       # Measure in milliseconds
        timet lh all te log read            # Measure and store in hashtable
        time /path/to/NODE_dcg_m.log.gz     # Parse logfile durations
        
        Note: Logfile can be gzipped format
        Note: Duration saved in $duration variable
        """,

    "41. Pipe to Unix: pipe":
        """
        Syntax: pipe <command> | <unix-command>
        Execute moshell command and pipe output to Unix command
        Supported interfaces: CPP, ECIM, YANG
        
        Purpose:
        For commands that do not natively support piping (mom, h, inv, etc.)
        Not needed for commands with native piping (lg, pmx, lh, etc.)
        
        Examples:
        pipe mom . . | less                         # View MOM with less
        pipe h lg | less                            # View help with less
        pipe get ^eutrancellfdd= ^cellid$ | sort -nk 3
        # Get cellId and sort by ascending value
        pipe inv | grep RRU                         # Filter inventory
        
        Note: Use only for commands without native piping support
        """,

    "42. Prompt/window title: p/w/pw/b":
        """
        Syntax: p <newPrompt>
        Syntax: w <newWindowTitle>
        Syntax: pw <newText>
        Syntax: b
        Change moshell prompt and/or window title
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        p <text>        Change prompt
        w <text>        Change window title
        pw <text>       Change both prompt and window title
        b               Toggle prompt bold (warning: long lines do not wrap correctly)
        
        Examples:
        p RNC01>                        # Change prompt
        w RNC01                         # Change window title
        pw RNC01                        # Change both
        p moshell\nNode                 # Multi-line prompt (use \n)
        b                               # Toggle bold
        moshell -v prompt=xxx node      # Set prompt at startup
        moshell -v prompt='moshell\nNode' node  # Multi-line at startup
        
        Note: Bold prompt causes line wrapping issues with long commands
        """,

    "43. Toggle proxy display: prox[+-]":
        """
        Syntax: prox[+-]
        Toggle display of proxy identities in get command output
        Supported interfaces: CPP, ECIM
        
        Commands:
        prox            Toggle proxy display on/off
        prox+           Enable proxy display (get_format=1)
        prox-           Disable proxy display (get_format=0)
        
        Behavior:
        - Default: Proxy identities not shown (get_format=0)
        - When enabled: Proxy printed at beginning of each line
        - Setting persists for session
        
        Examples:
        prox            # Toggle proxy display
        prox+           # Enable proxy display
        prox-           # Disable proxy display
        
        Note: Set default in ~/.moshellrc with get_format=1
        """,

    "44. Toggle colors: col":
        """
        Syntax: col
        Toggle display of colors in output
        Supported interfaces: CPP, ECIM
        
        Behavior:
        - Default: Colors enabled in te log read and cabrd printouts
        - Toggle on/off for session
        
        Examples:
        col             # Toggle colors on/off
        
        Note: Set default in ~/.moshellrc with show_colors variable
        """,

    "45. Toggle userLabel: ul":
        """
        Syntax: ul
        Toggle display of userLabel in st/lst and pget/lpget printouts
        Supported interfaces: CPP, ECIM
        
        Behavior:
        - Default: userLabel not shown
        - Toggle on/off for session
        
        Examples:
        ul              # Toggle userLabel display on/off
        
        Note: Set default in ~/.moshellrc with show_userlabel variable
        """,

    "46. Toggle confirmation: conf[bld][+-]":
        """
        Syntax: conf[bld][+-]
        Toggle confirmation on MO commands
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        confb           Toggle confirmation for bl/deb/set/acc commands
        confl           Toggle confirmation for lt/lc commands
        confbl          Toggle confirmation for both b and l commands
        confd           Toggle confirmation for del/rdel commands
        
        Options:
        +               Disable confirmation (set variable to 0)
        -               Restore previous confirmation value
        
        Behavior:
        - Default: Confirmation required (y/n)
        - Toggle on/off for session
        
        Examples:
        confb           # Toggle bl/deb/set/acc confirmation
        confl           # Toggle lt/lc confirmation
        confbl          # Toggle both
        confd           # Toggle del/rdel confirmation
        confb+          # Disable bl/deb/set/acc confirmation
        confb-          # Restore previous value
        
        Note: Set defaults in ~/.moshellrc with:
        - bldebset_confirmation
        - lt_confirmation
        - del_confirmation
        """,

    "47. Get before/after set: gs[+-]/gsg[+-]":
        """
        Syntax: gs[+-]
        Syntax: gsg[+-]
        Toggle display of old/new attribute value in set/bl/deb commands
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        gs              Get before set (show old value)
        gsg             Get before and after set (show old and new values)
        
        Options:
        +               Activate feature
        -               Restore previous value
        
        Behavior:
        - gs: Get performed before set, old value displayed
        - gsg: Get performed before and after set, old and new values displayed
        - No set if new value = old value (prints -No Change-)
        - If set accepted but value unchanged, prints >> Fail
        - Not applicable to multi-line attributes (Array of MoRef, Struct)
        
        Examples:
        gs              # Toggle get before set
        gsg             # Toggle get before and after set
        gs+             # Enable get before set
        gs-             # Restore previous value
        
        Note: Set default in ~/.moshellrc with gs_gsg:
        - gs_gsg=0: Both disabled
        - gs_gsg=1: gs enabled, gsg disabled
        - gs_gsg=2: gs disabled, gsg enabled
        """,

    "48. IP to decimal: ip2 days":
        """
        Syntax: ip2 days <ip-address> [> $variable]
        Convert IP address to decimal number
        Supported interfaces: CPP, ECIM, YANG
        
        Purpose:
        Convert IP address to decimal format for SQL database editing
        
        Examples:
        ip2 days 10.1.2.3               # Output: 10.1.2.3: -4127129085
        ip2 days 10.1.2.3 > $ip_db      # Store decimal in variable
        
        Note: Useful for editing IP fro table in SQL database where IPs stored as decimal
        """,

    "49. Decimal/hex to IP: d2ip/h2ip":
        """
        Syntax: d2ip <decimal-number> [> $variable]
        Syntax: h2ip <hex-number> [> $variable]
        Convert decimal or hexadecimal number to IP address
        Supported interfaces: CPP, ECIM, YANG
        
        Purpose:
        Decode IP addresses from T&E traces or COLI printouts
        
        Examples:
        d2ip 174329861              # Output: 174329861: 10.100.16.5
        h2ip 0xa641002              # Output: 0xa641002: 10.100.16.2
        d2ip 174329861 > $ip        # Store IP in variable
        h2ip 0xa641002 > $ip        # Store IP in variable
        
        Note: Useful for decoding IP addresses in traces/printouts where IPs shown as decimal/hex
        """,

    "50. Hex/decimal conversion: h2 days/d2 hours":
        """
        Syntax: h2 days <hex-number> [> $variable]
        Syntax: d2 hours <decimal-number> [> $variable]
        Convert integer to hexadecimal or vice versa
        Supported interfaces: CPP, ECIM, YANG
        
        Examples:
        d2 hours 10                      # Output: 0xA
        h2 days a                       # Output: 10
        h2 days 0xa                     # Output: 10
        d2 hours 10 > $var               # Store 0xA in variable
        h2 days a > $var                # Store 10 in variable
        """,

    "51. Hex/binary conversion: h2b/b2 hours":
        """
        Syntax: h2b <hex-number> [> $variable]
        Syntax: b2 hours <binary-number> [> $variable]
        Convert binary to hexadecimal or vice versa
        Supported interfaces: CPP, ECIM, YANG
        
        Examples:
        b2 hours 101011                  # Output: 2B
        h2b a                       # Output: 1010
        h2b 0xa                     # Output: 1010
        b2 hours 10100011 > $var         # Store A3 in variable
        h2b a > $var                # Store 1010 in variable
        """,

    "52. Binary/decimal conversion: d2b/b2 days":
        """
        Syntax: d2b <decimal-number> [> $variable]
        Syntax: b2 days <binary-number> [> $variable]
        Convert binary to decimal or vice versa
        Supported interfaces: CPP, ECIM, YANG
        
        Examples:
        b2 days 101011                  # Output: 43
        d2b 45                      # Output: board_0101101
        b2 days 10100011 > $var         # Store 163 in variable
        d2b 10 > $var               # Store 1010 in variable
        """,

    "53. RBS IP mapping: rb2ip (RNC only, OSSRC only)":
        """
        Syntax: rb2ip [<iublink>] [> $variable]
        Print mapping of RNC IubLink MOs to RBS O&M IP addresses
        Supported interfaces: CPP (RNC only, OSSRC only)
        
        Examples:
        rb2ip                       # Print all IubLink to RBS IP mappings
        rb2ip Iub-14                # Print RBS IP for IubLink=Iub-14
        rb2ip Iub-14 > $var         # Store RBS IP in variable
        """,

    "54. Convert Evo8300 T&E ramdisk: z2f (Evo8300 only)":
        """
        Syntax: z2f [<zipfile>]
        Convert Evo8300 T&E ramdisk zipfile to text file
        Supported interfaces: CPP (Evo8300 only)
        
        Workflow:
        1. Collect ramdisk logs with lg2 command
        2. Convert zipfile to text with z2f command
        
        Examples:
        lg2                         # Collect all T&E disk/ramdisk logs
        lg2 -b mp -m 3 hours             # Collect last 3 hours logs from mp boards
        z2f /path/to/zipfile        # Convert zipfile to readable text
        
        Note: Ramdisk logs located at /tsRamdisk/Snapshots on node
        """,

    "55. ENM-CLI commands: enm":
        """
        Syntax: enm <command>
        Run ENM-CLI command (cmedit or alarm) or ENM-CLI command file
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        enm alarm <args>            Run alarm command
        enm cmedit <args>           Run cmedit command
        enm run <commandfile>       Run command file with cmedit/alarm commands
        
        Documentation:
        https://cpistore.internal.ericsson.com/elex?LI=EN/LZN7030220R2CY&FN=1_1553-CNA4032979Uen.CV.html
        
        Examples:
        enm alarm get * -cri -maj -min -war
        # Show all active alarms in whole network
        
        enm cmedit get * NetworkElement
        # List all connected nodes
        
        enm cmedit get * MeContext.* -t
        # Show MeContext data for all connected nodes
        
        enm cmedit get <nodename> ManagedElement.*
        # Show ManagedElement attributes for given node
        
        enm cmedit get * EUtranCellFDD.(operationalState,administrativeState) -t
        # Show state of all EUtranCellFDD MOs in whole network
        
        enm cmedit get * EUtranCellFDD.(operationalState==DISABLED,administrativeState) -t
        # Show state of all disabled EUtranCellFDD MOs in whole network
        
        enm run /path/to/commandfile.txt
        # Run command file containing cmedit and/or alarm commands
        
        pipe irun ;enm cmedit get * ENodeBFunction -t;enm cmedit get * GNBDUFunction -t |
        $gawk 'NF==2&&$NF==1{sub(/\s.*$/,"");nt[$NF]=$NF};END{n=asort(nt);for(i=1;i<=n;i++) print nt[i]}'
        # Print list of RadioNodes with LTE/NR, output to mobatch sitefile
        
        Restrictions:
        - Double-quotes must be escaped with backslash (e.g., enm alarm get * -sp \"Service Degraded\" -t)
        - Single-quotes may also work in some cases
        - Command blocked from running in mobatch
        - Only cmedit and alarm commands allowed
        - cmedit subcommands import/export/blacklist are blocked
        """,

    "56. Password encoding/file encryption: encpw[f]":
        """
        Syntax 1: encpw [<password>] [> $variable]
        Syntax 2: encpwf <file> [<password>|null]
        Encode password or encrypt .mos/.xml command file
        Supported interfaces: CPP, ECIM, YANG
        
        Syntax 1 - Encode password:
        encpw                       # Prompt for password
        encpw <password>            # Encode password on command line
        encpw mypassword > $pw      # Store encoded password in variable
        
        Syntax 2 - Encrypt file:
        encpwf <file>               # Prompt for encryption password
        encpwf <file> <password>    # Encrypt with specified password
        encpwf <file> null          # Encrypt with default password
        
        Examples:
        encpw SecretPassword        # Returns: ENC@:U2FsdGVkX1+r/ult+DVXg5vLcc34ZSv5uKKfFXUovE7j9A==
        encpwf /path/to/file.mos    # Creates file.mos.enc
        run /path/to/file.mos.enc   # Execute encrypted .mos file
        encpwf /path/to/cmds.xml    # Creates cmds.xml.enc
        netconf /path/to/cmds.xml.enc   # Execute encrypted .xml file
        
        Note: Keep ENC@: or ENC?: prefix when using encoded password
        Note: Set file_password variable in moshellrc to avoid password prompt
        """,

    "57. Generate read-only moshell: mos2ro":
        """
        Syntax: mos2ro <moshell.zip> [/path/to/destinationfolder/]
        Generate read-only moshell installation package
        Supported interfaces: CPP, ECIM, YANG
        
        Blocked operations in read-only version:
        - MO create/delete/set/action
        - Scanner create/delete
        - Commands: mon, fro, sql, pgu
        
        Examples:
        mos2ro /home/user/moshell10.0v.zip
        # Creates moshellreadonly10.0v.zip in temp folder
        
        mos2ro /home/user/moshell20.0c.zip /home/user/
        # Creates moshellreadonly20.0c.zip in /home/user/
        """,

    "58. Wait command: wait":
        """
        Syntax: wait <delay>|<newtime>
        Wait for duration (hrs/mins/secs/rops/microsecs) or until specified time
        Supported interfaces: CPP, ECIM, YANG
        
        Time units:
        <number>        Seconds (default)
        <number>u       Microseconds
        <number>m       Minutes
        <number>h       Hours
        <number>r       ROP periods (default: 15min, change with uv rop_period)
        <number>r+/-<s> ROP periods plus/minus seconds
        HH:MM           Wait until time
        HH:MM:SS        Wait until time with seconds
        YYYYMMDD.HHMMSS Wait until date and time
        
        Examples:
        wait 2                      # Wait 2 seconds
        wait 500000u                # Wait 500,000 microseconds
        wait 3 minutes                     # Wait 3 minutes
        wait 4 hours                     # Wait 4 hours
        wait 5r                     # Wait 5 ROP periods
        wait 0r                     # Wait until current ROP finishes
        wait 5r-60                  # Wait 5 ROPs minus 60 seconds
        wait 3r+30                  # Wait 3 ROPs plus 30 seconds
        wait 16:30                  # Wait until 16:30
        wait 9:45:30                # Wait until 9:45:30
        wait 20130728.094530        # Wait until 2013-07-28 09:45:30
        
        Note: If time is before current time, waits until next day
        Note: Abort with CTRL-C
        """,

    "59. Write to file: wf[o][a][t]":
        """
        Syntax: wf[o][a][t] <file>
        Write lines to file (end with EOF or eof)
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        o   Overwrite file if exists
        a   Append to file if exists
        t   Translate scripting variables before writing
        
        Behavior:
        - Without options: Abort if file exists
        - Write lines until EOF or eof is entered
        
        Examples:
        wf $tempdir/myfile.txt
        EUtranCellFDD administrativeState 0
        EUtranCellTDD operationalState 1
        EOF
        
        wfo /path/to/file.txt       # Overwrite if exists
        wfa /path/to/file.txt       # Append if exists
        wft /path/to/file.txt       # Translate variables
        """,

    "60. Exit script: return":
        """
        Syntax: return
        Exit command file without exiting moshell
        Supported interfaces: CPP, ECIM, YANG
        
        Restrictions:
        - Cannot be used inside for loop
        - Only in if/else not contained in for loop
        - Use break to exit for loop first, then return
        
        Example:
        for 60
            $return = 0
            facc 0 manualrestart 0 0 0
            trun $moshelldir/cmdfiles/rnc_commands.mos
            if $command_result = 1
                $return = 1
                break
            fi
        done
        if $return = 1
            l echo "TEST FAILED"
            return
        fi
        l echo "TEST OK"
        """,

    "61. Load file: lf[c]":
        """
        Syntax: lf[c] <file>
        Load moshellrc file or offline COLI file
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        c   Load offline COLI file (only in offline mode)
        
        Examples:
        lf /home/user/tools/moshell/jarxml/moshellrc
        # Load moshellrc file
        
        lfc /home/moshell/moshell_logfiles/logs_moshell/dcg/RNC12/140101_1453/RNC12_dcg_m.log.gz
        # Load offline COLI file (offline mode only)
        
        Note: Can be run from moshell prompt or called from within moshellrc file to source additional moshellrc files
        """,

    "62. Print variable: print":
        """
        Syntax: print <text>|$variable
        Print line or variable value
        Supported interfaces: CPP, ECIM, YANG
        
        Examples:
        print $var                  # Print variable value
        print $table[$var]          # Print array element
        print "Processing $mo"      # Print text with variable
        """,

    "63. Server Maintenance - disk usage: smd[slcr]":
        """
        Syntax: smd[slcr] [-m <days>] [-s <size>] [-f <filter>] [-o a|s|n] [-u <user>|all] [-d <directory>] [-n <max>]
        Server Maintenance - disk usage
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        l       List files
        r       Remove files
        c       Compress files (using gzip)
        
        Switches:
        -d <directory>      Directory to process (default: $logdir)
        -u <user>|all       File owner (default: all if root, else current user)
        -n <max>            Max number of files to list (default: 20)
        -m <days>           Minimum age in days (default: 1)
        -s <size>           Minimum file size in B/K/M/T/G (default: 0)
        -f <name>           File name filter (regex)
        -o [a|s|n]          Sort order: a=age, s=size, n=name (default: s)
        
        Examples - diagnostics with smd:
        smds -n 15
        # Show disk usage summary, max 15 largest files/directories
        
        smds -d /home/user/moshell
        # Show disk usage of /home/user/moshell folder
        
        smd -d /var/opt/ericsson
        # Show disk usage of /var/opt/ericsson folder
        
        smdl -m 30 -s 1M -f /logs_mobatch/.*\.log$ -o a
        # Show files: size ≥1M, age ≥30 days, in logs_mobatch, name ends with .log, sort by age
        
        smdl -d /home/user/moshell_logfiles/logs_mobatch -m 10 -s 1M -o s
        # Show files in logs_mobatch: age ≥10 days, size ≥1M, sort by size
        
        Examples - cleanup with smd:
        smdr -m 30 -f /A.*.xml.gz$
        # Remove files: age ≥30 days, name matching A.*.xml.gz
        
        smdr -m 30 -n _ropfiles.zip$
        # Remove files: age ≥30 days, name matching _ropfiles.zip
        
        smdc -m 30 -o n
        # Compress logfiles aged ≥30 days, sort by filename
        
        smdr -m 7 -f logs_moshell/(tempfiles|cache)/
        # Remove moshell tempfiles older than 7 days
        
        Examples - cleanup with cronjobs:
        # Example cronjobs to remove ropfiles >30 days and compress logfiles >30 days
        # Jobs run every Saturday at 1:00 am
        # minute (0-59),
        # | hour (0-23),
        # | | day of the month (1-31),
        # | | | month of the year (1-12),
        # | | | | day of the week (0-6 with 0=Sunday).
        # | | | | | command(s)
        # | | | | | |
        00 01 * * 6 find /home/user/moshell_logfiles -type f -name 'A*.1.xml.gz' -mtime +30 -exec rm -f {} \;
        00 01 * * 6 find /home/user/moshell_logfiles -type f -name '*_ropfiles.zip' -mtime +30 -exec rm -f {} \;
        00 01 * * 6 find /home/user/moshell_logfiles -type f -name '*.log' -mtime +30 -exec gzip -f {} \;
        00 03 * * * find /home/user/moshell_logfiles/logs_moshell/lttng-traces -type f -mtime +3 -exec rm -f {} \;
        """,

    "64. Split file: split":
        """
        Syntax: split [<size>] <file>
        Split a file into smaller files for upload to MHWeb or SMSWeb
        Supported interfaces: CPP, ECIM, YANG
        
        Arguments:
        <size>      Maximum size of chunks (default: 250M, needed for CSRs in SMS)
        <file>      Path of file to split (e.g., path to dcgm.zip)
        
        Behavior:
        - File split into files named <filename>.x[00-99]
        - Same filename with extension "x" followed by numbers 00 to 99
        - To recombine: cat filename.x?? > filename
        
        Examples:
        split dcgm.zip
        # Split dcgm.zip into 250M chunks: dcgm.zip.x00, dcgm.zip.x01, etc.
        
        split 100M enb101_191016_123959_dcgm.zip
        # Split into 100M chunks
        
        cat enb101_191016_123959_dcgm.zip.x?? > enb101_191016_123959_dcgm.zip
        # Recombine split files
        """,

    "65. DIA user session: dia[v|x|g|gu|k|kf|ls|ds|os|pn|ln|dn|le|lv|ac|pc|lc|sa|pfs|lfs|pfm|lns]":
        """
        Syntax: dia[v|x|g|gu|k|kf|ls|ds|os|pn|ln|dn|le|lv|ac|pc|lc|sa|pfs|lfs|pfm|lns] [<ME addr|ME Name> <ME addr|ME name> <ME addr|ME name>]
        Create DIA user session with connections to primary ME(s) and neighbor ME(s)
        Supported interfaces: ECIM, YANG
        
        Note: Recommended to connect via TLS (see chapter 2.7)
        Note: When several MEs specified, they must be same type (RN, vPP, etc.)
        Note: TLS connection auto-sets diagw_* uservariables (credentials, workstation addresses)
        
        Options:
        v       Print dia-gateway binary version
        x       Convert lttng trace commands to yaml trace configuration file
        g       Start dia gateway and lttng-relayd, create session with ME IPs
        gu      Same as g but also starts TraceRouter utility for EMCA trace streaming
        k       Terminate dia gateway, lttng-relayd, and TraceRouter processes
        kf      Same as k but force close TraceRouter even when owned by another user
        ls      List session details based on <sessionid|userid> (all if no value)
        ds      Delete session based on sessionid
        os      Override Dia-Agents connected to other user(s)/Gateways
        pn      Store entities from load file for specific sessionid into DIA Gateway
        ln      List entities of specific sessionid in DIA Gateway
        dn      Delete entities for specific sessionid in DIA Gateway
        le      List enabled events of ME from DIA-Agent
        lv      List available events of ME from DIA-Agent
        ac      Activate configuration for specific sessionid
        pc      Passivate configuration for specific sessionid
        lc      List configuration for specific sessionid
        sa      Get agent status for specific instance name
        pfs     Change default storage location of snapshots
        lfs     Get flight recorder status for specific instance name
        pfm     Set maximum number of snapshots on diagateway per session
        lns     Get entities status (collections, configuration state) from DIA-Agents
        
        Examples - Basic:
        diav                                # Print dia-gateway version
        diag                                # Start dia gateway and lttng-relayd
        diag 127.0.0.1 127.0.0.2            # Start and create session with ME IPs
        diag 127.0.0.1,127.0.0.2            # Primary ME 127.0.0.1, neighbor 127.0.0.2
        diag /home/user/setup.yaml          # Start and create session from yaml file
        diagu 127.0.0.1                     # Start with TraceRouter utility
        diak                                # Terminate dia gateway processes
        diakf                               # Force terminate TraceRouter
        
        Examples - Session management:
        dials                               # List all sessions
        dials 1                             # List session details for session 1
        diads 1                             # Delete session 1
        diaos 1                             # Override Dia-Agents for session 1
        
        Examples - Entity management:
        diapn 1 xyz.yaml                    # Store entities from yaml for session 1
        diapn 1 xyz.yaml 3                  # Store entities, set reactivated=3
        dialn 1                             # List entities for session 1
        diadn 1                             # Delete entities for session 1
        
        Examples - Event management:
        diale 1 12121212                    # List enabled events for session 1, instance 12121212
        diale 1 /path/to/instance.yaml      # List enabled events from yaml file
        dialv 1 12121212                    # List available events for session 1, instance 12121212
        dialv 1 /path/to/instance.yaml      # List available events from yaml file
        
        Examples - Configuration:
        diaac 1 config_xyz                  # Activate config for session 1
        diaac 1 config_xyz 3                # Activate config, set reactivated=3
        diapc 1                             # Passivate config for session 1
        diapc 1 config_xyz                  # Passivate specific config
        dialc 1                             # List config for session 1
        
        Examples - Status and storage:
        diasa 1 12121212                    # Get agent status for session 1, instance 12121212
        diapfs /home/user                   # Set snapshots storage path
        dialfs 1 12121212                   # List snapshots matching filters
        diapfm 3                            # Set max snapshots to 3
        dialns 1                            # Get entities status for session 1
        dialns -i 12121212 1                # Get status for instance 12121212, session 1
        
        Flags for dialns:
        -i <instanceid>     Filter by instance ID
        -n <nodeid>         Filter by node ID
        -d <datatype>       Filter by data type
        
        Examples - Trace conversion (diax):
        diax /path/to/lttng_commands.txt
        # Convert lttng commands from file to yaml
        
        diax stdin
        # Convert lttng commands from terminal (default datatype: LTTng)
        
        diax stdin BBI
        # Convert lttng commands from terminal with datatype BBI
        
        Example lttng trace commands:
        lttng enable-event -c c1 --userspace bbnr_scheduler:SCH_390_draPuschIcc
        lttng enable-event -c c1 --userspace com_ericsson_pp_fp_pdcp:DEBUG*
        
        Note: Example yaml file for option g: moshell/examples/misc/yaml.txt
        """,

    "66. Command aliases: alias[f]/unalias":
        """
        Syntax: alias[f] <alias> <command>
        Syntax: unalias <alias>|all
        Define or remove command aliases
        Supported interfaces: CPP, ECIM, YANG
        
        Options:
        f   Multi-command alias (separate with semicolons, use \x3b for literal semicolon)
        
        Arguments:
        $1, $2, etc     Positional variables for alias arguments
        
        Examples:
        alias                       # List all aliases
        alias ter te log read       # Single command alias
        aliasf test lt all;st cell;al   # Multi-command alias
        aliasf test lhsh $1 te log read # Alias with argument
        aliasf test lt all;ma $1 $2;st $1   # Alias with two arguments
        unalias ter                 # Remove alias
        unalias all                 # Remove all aliases
        
        Note: Store permanently in ~/.moshellrc
        Note: Moshell commands take precedence over aliases
        """,

    "67. Background jobs: bg[g]/bgs/bgw":
        """
        Syntax: bg[g] <commands>
        Syntax: bgs
        Syntax: bgw [<id(s)>|all] [<maxtime>]
        Run moshell commands in background or check job status
        Supported interfaces: CPP, ECIM, YANG
        
        Commands:
        bg[g] <commands>    Run commands in background (g=gzip log on completion)
        bgs                 Check status of all background jobs
        bgw [<id(s)>|all] [<maxtime>]  Wait for jobs to complete
        
        Variables:
        $bg_id              Job ID
        $bg_pid[id]         Process ID
        $bg_status[id]      RUNNING or FINISHED
        $bg_log[id]         Logfile path
        $bg_runtime[id]     Duration in seconds
        
        Examples:
        bg dcgm                     # Run in background
        bgg cabx;al;str             # Run in background, gzip log
        bg l+ $logdir/$ipaddress_kget.log ; lt all ; kget ; l-
        # Run with custom logfile
        bgs                         # Check job status
        bgw 2                       # Wait for job 2
        bgw 2,3,5                   # Wait for jobs 2, 3, 5
        bgw                         # Wait for all jobs
        bgw all 1800                # Wait max 1800 seconds per job
        """,

    "68. Loadmodule/UpgradePackage lookup: lmid[c][h]/upid[om]":
        """
        Syntax: lmid[c][h] <pattern>|refresh
        Syntax: upid[om] <pattern>|refresh
        Translate loadmodule/upgradepackage product number or T&E error codes
        Supported interfaces: CPP, ECIM
        
        Commands:
        lmid <pattern>      Lookup LM name by product number or vice versa
        lmidc               Print error codes list (aal2/mtp3/sccp/utrancell)
        lmidh               Print HW translation table
        upid <pattern>      Lookup UP release/CPP version by product number
        upidm               Print CXP to MOM version table
        upido               Print overview (major SW releases mapping only)
        
        Behavior:
        - Lookup by product number: Returns LM/UP name
        - Lookup by name: Returns product number(s)
        - Auto-refresh if no match found
        - Manual refresh: lmid refresh or bo command
        
        LM name display in OSE commands:
        print_lmid=0        Disabled (default)
        print_lmid=1        Show in ls, pglist, ps
        print_lmid=2        Show in ls, pglist, ps, te log read
        
        Examples:
        lmid 2517                   # Lookup LM name for product number 2517
        lmid aal2                   # Lookup product number(s) for LM name aal2
        lmidc                       # Print error codes list
        lmidh                       # Print HW translation table
        lmid refresh                # Update moshell LM reference file
        upid 2014                   # Lookup release/CPP version for UP 2014
        upidm                       # Print CXP to MOM version table
        upido                       # Print major SW releases overview
        
        Use case:
        When viewing /d/loadmodules or /c/loadmodules_norepl with print_lmid=1,
        LM names appear next to product numbers for easier identification
        
        Note: See Section 2.4 for user variables configuration
        Note: Auto-refresh updates reference file with missing LM names
        """,
}

MOSHELL_INSTALLATION = {
    "2.1 Installation for Linux and MacOS": """
        Prerequisites: OpenJDK from Azul Zulu, moshellxxx.zip
        
        Installation Steps:
        1. Copy moshellxxx.zip to home directory (NOT inside moshell folder)
        2. cd <folder>
        3. unzip -o moshellxxx.zip
        4. bash moshell_install
        5. Enter installation directory (recommended: ~ for HOME)
        6. Enter Java path (use OpenJDK from Azul Zulu)
        7. Update PATH:
           Linux:  echo 'export PATH="$PATH:$HOME/moshell"' >> ~/.bashrc
           MacOS:  echo 'export PATH="$PATH:$HOME/moshell"' >> ~/.zshrc
        
        Example:
        cp moshell_23.1q.zip ~/
        cd ~
        unzip -o moshell_23.1q.zip
        bash moshell_install
        echo 'export PATH="$PATH:$HOME/moshell"' >> ~/.bashrc
        source ~/.bashrc
        moshell -v
        
        Note: Installing over existing version preserves custom files and backs up old version
        """,

    "2.2 Installation for Windows (Cygwin)": """
        Prerequisites: Cygwin 64-bit, OpenJDK, moshellxxx.zip
        
        Cygwin Setup (if not installed):
        1. Download setup-x86_64.exe from cygwin.com
        2. Run as administrator, install to C:\cygwin64
        3. Select packages: zip, unzip, postgresql, gnuplot-base, libglib2.0_0, libssp0, zlib, libxml2,
           curl, inetutils, openssh, openssl, perl, perl-XML-Simple, perl-IO-Tty,
           python39, python39-pexpect, python39-requests, jq
        4. Download cygwin_install.txt to C:/cygwin64
        5. Run: cd c:\cygwin64 && bin\perl.exe cygwin_install.txt
        6. Open new Cygwin terminal (should be black with white text)
        
        MoShell Installation:
        1. Copy moshellxxx.zip to ~/
        2. unzip -o moshellxxx.zip
        3. bash moshell_install
        4. Enter installation directory (recommended: ~)
        5. Enter Java path: java
        
        Java Setup:
        Install OpenJDK from Azul Zulu, then add to ~/.moshellrc:
        java=/cygdrive/c/java/openjdk/jdk-17/bin/java
        
        Example:
        cp /mnt/c/Users/myuser/Downloads/moshell_23.1q.zip ~/
        cd ~
        unzip -o moshell_23.1q.zip
        bash moshell_install
        moshell <ip-address>
        """,

    r"2.3 Installation for Windows (WSL)": r"""
        Prerequisites: Windows 10 build 16215+, WSL, Ubuntu/Debian, moshellxxx.zip
        
        WSL Setup (if not installed):
        1. Open PowerShell as administrator:
           Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Windows-Subsystem-Linux
        2. Restart computer
        3. Install Ubuntu/Debian from Microsoft Store
        4. Launch and create username/password
        5. Update system:
           sudo apt update && sudo apt upgrade
           sudo apt-get install unzip zip postgresql vim gnuplot libglib2.0-0 inetutils* expect binutils
           sudo apt-get install openssh-server openssl libxml-simple-perl libio-pty-perl default-jre
           sudo apt-get install python3.8 python3-pip
           sudo dpkg-reconfigure tzdata
        
        MoShell Installation:
        1. Copy moshellxxx.zip from Windows to WSL:
           cp /mnt/c/users/myuser/downloads/moshellxxx.zip ~/
        2. unzip -o moshellxxx.zip
        3. bash moshell_install
        4. Update PATH:
           echo 'export PATH="${PATH}:$HOME/moshell"' >> ~/.bashrc
        
        Upgrade to WSL2 (optional, better performance):
        1. Check BIOS virtualization enabled (Task Manager > Performance > CPU)
        2. Enable Virtual Machine:
           dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
        3. Set WSL2 default:
           wsl --set-default-version 2
        4. Restart computer
        5. Convert existing:
           wsl --set-version Ubuntu-20.04 2
        
        Example:
        cp /mnt/c/users/myuser/downloads/moshell_23.1q.zip ~/
        cd ~
        unzip -o moshell_23.1q.zip
        bash moshell_install
        echo 'export PATH="${PATH}:$HOME/moshell"' >> ~/.bashrc
        source ~/.bashrc
        moshell <ip-address>
        
        Note: WSL file system accessible from Windows at \\wsl.localhost\Ubuntu-XXX
        Note: Windows files accessible from WSL at /mnt/c/...
        """,

    "2.5 Ports used by moshell": """
        Firewall ports required between moshell client and nodes.
        
        CPP nodes (RNC/MGW/ENB/WRBS):
        • CORBA: 56834 (unsecure), 56836 (secure)
        • HTTP/HTTPS: 80/443
        • SSH/SFTP: 22
        • Monitor: TCP 33077-33087, UDP 33078-33079
        • Optional: Telnet 23, FTP 21
        
        RCS/COM nodes (MSRBS/C6610/CloudRadioNode):
        • HTTPS: 443 (Baseband), 3443 (vRAN)
        • SSH: 830 (NETCONF), 2023 (COMCLI), 4192 (COLI)
        • SFTP: 22 (from node), 2024 (to node)
        • TLS: 6513 (NETCONF), 9830 (COMCLI), 9831 (COLI), 9921 (FTPES)
        • DIA: 11880 (to node), 11881-11907 (from node)
        • Trace: TCP 5342-5362 (CPM, bidirectional), UDP 33079 (EMCA, from node)
        • Optional: TCP 10001-11000 (from node, for export_method=0)
        
        AppSS/ADP Cloud RAN nodes (vCU/vDU):
        • SSH: 830 (NETCONF), 9022 (SFTP)
        • TLS: 6513 (NETCONF), 9021 (FTPES), 9831 (COLI)
        • DIA: 11880 (to node), 11881-11907 (from node)
        • SNMP: UDP 161 (bidirectional)
        
        Other ECIM/COM nodes:
        • Pico: 22 (SFTP), 830 (NETCONF), 9830 (COMCLI)
        • Others: 22 (APG43L), 830 (PGM), 2024 (BSP)
        
        Important Notes:
        • Port scanning at startup determines node type (CPP/RCS/EPIC/CBA)
        • If ports unavailable at startup, node type may be misidentified → restart session
        • If port 4192 unavailable when first COLI command runs → COLI assumed unsupported → run "bor" or restart
        
        Direction: Client→Node (except: 22/33079/5342-5362/9921/11881-11907)
        Reference: CPI "Node Hardening"
        """,
}

MO_IDENTIFICATION = {
    "3.1 MO Identification": 
    """
        RDN : Relative to parent: AtmPort=MS-24-1
        LDN : Within node: ManagedElement=1,TransportNetwork=1,AtmPort=MS-24-1
        FDN : Full network path: SubNetwork=AUS,ManagedElement=1,TransportNetwork=1,AtmPort=MS-24-1
    """,

    "3.2 Addressing MOs": """
        1. all - All MOs (or . or *)
           get all userlabel
        
        2. Proxy IDs - Individual/ranges
           pr 0 2 5 | pr 4-10 | pr 10-4 | pr 0 2 3-5 8 10-12
        
        3. Link handler - PluginUnit/Spm only
           acc board_01400 restart | bl board_01900/sp0.lnh
        
        4. MO Group - User-defined (ma/lma, hget/lhget, lk/llk, st/lst, pdiff/lpdiff)
        
        5. Board Group - Mapped to boards
           baw sccp sccp; bl sccp | acc mod10 restart
        
        6. MO-Filter (regex)
           pr ms-24-1              # RDN match
           lpr ms-24-1             # LDN match + children
           pr ms,slot=5,plug       # LDN match
           lpr ms,slot=5,plug      # LDN match + children
        
        Test with pr/lpr before get/set/acc/cr/del
        """,

    "3.4 Attribute Values": """
        1. Struct: attr1=val1[,attr2=val2]...
           set mtp3bspitu sppriority prioslt=2,prioco=2
        
        2. MoRef: LDN without ManagedElement=1
           lset AtmPort=1221,VplTp=vp1 atmTrafficDescriptor transportnetwork=1,atmtrafficdescriptor=C1P4500
        
        3. Array of MoRefs: Space-separated
           set jvm admclasspath loadmodule=oms loadmodule=vbjorb
        
        4. Array of Struct: Semicolon-separated
           set rncfunction aliasPlmnIdentities mcc=300,mnc=23,mnclength=2;mcc=345,mnc=32,mnclength=2
        
        5. Array of primitives: Comma or space-separated
           set antfeedercable=6 ulattenuation 10,10,10,10,10,10,10,10,10
           set cell=3041 ActiveOverlaidCDMAChannelList true,true,false,true
        
        6. Array with ranges: Dash notation
           set IpInterface=1,DscpGroup=1 dscpValues 1-5,23-26  # 1,2,3,4,5,23,24,25,26
        
        7. Empty: Leave blank (set), null/d (cr), null (acc)
        
        8. EcimPassword: cleartext=true,password=mysecret | Use setp for secure input
        """,

    "3.5 Command Line Keys": """
        Command line uses Readline library from bash.
        
        Navigation:
        • Right arrow or Ctrl-f - move forward one character
        • Left arrow or Ctrl-b - move backward one character
        • Up arrow - previous command in history buffer
        • Down arrow - next command in history buffer
        • Ctrl-a or <home> - go to beginning of line
        • Ctrl-e or <end> - go to end of line
        • Alt-f - move forward one word
        • Alt-b - move backward one word
        
        Editing:
        • Backspace - delete one character backward
        • Ctrl-d or <del> - delete one character forward
        • Ctrl-u - erase all characters backward
        • Ctrl-k - erase all characters forward
        
        Clipboard:
        • Select or Select + Ctrl-<insert> - copy to clipboard
        • <insert> or Shift-<insert> - paste from clipboard
        
        History filter: Type prefix + Up/Down
        """,

    "3.6 Piping": """
        Native: te log read | grep ERROR | lh mp te log read | grep ERROR
        
        MO commands workaround:
        l+; prod loadmodule; l-; l sort $logfile; l grep -i basic $logfile
        """,
}


SCRIPTING = {
    "6.1 Preset Variables": """
        Variables automatically set by MoShell during operation.
        
        ### STARTUP VARIABLES (Set immediately after MoShell startup):
        $logdir             # Path to moshell_logfiles/logs_moshell directory
        $moshelldir         # Path to moshell directory
        $gawk               # Path to gawk
        $ipaddress          # IP address of connected node
        $moshell_version    # MoShell version
        $tempdir            # Path to temporary files directory (deleted at session end)
        $uname              # Output from "uname -a" command (OS info)
        
        ### MOM VARIABLES (Set after MOM parsed):
        $momversion         # MOM version (e.g., RNC_NODE_MODEL_E_5_3, MGW_NODE_MODEL_R3_9_0)
        $cellomomversion    # CPP MOM version (3.3, 4.3, 5.1, etc)
        $momdocnumber       # MOM document number (e.g., 15554-AXD10503/1)
        $momdocrevision     # MOM document revision (e.g., Z1)
        $background_pid     # Process ID of background process (e.g., l $moncommand > $logfile &)
        $rats               # List of RATs supported (G, L, W, N). Set after "lt all"
        $gnbfunctions       # List of NR functions (C=CUCP, U=CUUP, D=DU). Set after "lt all"
        $ratsconfig         # LTE/NR deployment scenario (TDD/FDD, LB/HB/MB). Set after "cvls"
        
        ### MO COMMAND VARIABLES (Set after running MO commands):
        $mibprefix          # MibPrefix of FDN (e.g., SubNetwork=OSS,SubNetwork=RNC1,MeContext=RBS3)
        $cppversion         # CPP version from current UpgradePackage
        $nr_of_mos          # Number of MOs printed by last pr/st/get/prod/fro/set/del/acc
        $nr_of_mos_ok       # Number of MOs successfully operated by last set/del/acc
        $command_result     # Result of cr/pcr/pset/trun commands (0=success, 1=failure)
        $returncode         # Result of any moshell command (0=success, 1=failure)
        $action_result      # Return value of acc command
        $nr_of_alarms       # Number of active alarms. Set after "al" command
        $nr_of_cvs          # Number of CVs on node. Set after "cvls" command
        $nr_of_scanners     # Number of scanners printed by last pst/pgets/pdel/pbl/pdeb
        $nr_of_counter_instances  # Number of counter instances from last pgetsn
        $moncommand         # Command to start monitor client after "mon" command
        
        ### BOARD VARIABLES (Set after bp/bo commands):
        $coremp_pos         # Positions of core MPs (e.g., board_01000:001100)
        $coremp_type        # Board types of core MPs (e.g., GPB53:GPB53)
        $coremp_hw          # HW platform of MSRBS Baseband (G2, G3.0, G3.1, G4)
        $nr_of_boards       # Number of boards in board group
        
        ### CV/UPGRADE VARIABLES (Set after cvcu/cvls command):
        $nr_of_cvs          # Number of CVs on node
        $currentUP          # Product number and revision of current UpgradePackage
        $currentSW          # Release name (e.g., L17A.3) of current UpgradePackage
        $swName             # Product name of active SwVersion (MSRBS, vRC, vPP, etc). COM only
        
        ### LOGFILE/UNDO VARIABLES (Set after l+/u+/u-/u!/diff commands):
        $logfile            # Currently open logfile. Set after "l+", persists after "l-"
        $undologfile        # Undo logfile. Set after "u+/u+s", persists after "u-"
        $undocommandfile    # Command file to undo operations. Set after "u-"
        $undodelcommandfile # File with delete commands (simulated undo mode "u+s" only)
        $undotrunfile       # File generated by "u!" command (trun format)
        $undoxmlfile        # File generated by "u!" command (netconf format)
        $diffcsvfile        # Result file from "diff" command
        $diffcmdfile        # Command file from "diff" command
        
        ### PASSWORD VARIABLE (Set after telnet/SSH or FTP/SFTP login):
        $password           # Node password (content not printable, only shows empty/not empty)
        # Set to empty to force password re-check: $password =
        
        ### OTHER VARIABLES:
        $nr_of_vars         # Number of variables printed by last "pv" command
        $nr_of_lines        # Set after readfile/testfile functions:
                            # - testfile: 0=file not exist, 1=file exists
                            # - readfile: 0=file not exist, N=number of lines if exists
        
        ### USAGE EXAMPLES:
        
        Example 1: Check if file exists using testfile
        $lineContent = testfile(/path/to/myfile)
        if $nr_of_lines = 0
            l echo "File not found!"
            return
        fi
        
        Example 2: Read file and process lines
        $lineContent = readfile(/path/to/myfile)
        if $nr_of_lines = 0
            l echo "File not found!"
            return
        fi
        for $lineNumber = 1 to $nr_of_lines
            if $lineContent[$lineNumber] ~ thispattern
                print We found it! The line is $lineNumber.
                return
            fi
        done
        
        Example 3: Check command success
        st cell
        if $returncode = 0
            print Command succeeded, found $nr_of_mos cells
        else
            print Command failed
        fi
        
        Example 4: Use MOM version in script
        if $momversion ~ RNC_NODE_MODEL
            print This is an RNC node
        elif $momversion ~ MGW_NODE_MODEL
            print This is an MGW node
        fi
        
        Example 5: List all scripting variables (via pv command)
        $logdir = /home/eanzmagn/moshell_logfiles/logs_moshell
        $momversion = RNC_NODE_MODEL_E_5_3
        $moshelldir = /home/eanzmagn/tools/moshell
        $cellomomversion = 4.3.1
        $gawk = /home/eanzmagn/tools/moshell/gawk
        $ipaddress = 10.1.128.17
        $moshell_version = 6.1
        $nr_of_mos = 1
        $password = *******
        
        Note: These variables are handy when scripts need to know SW revision, node type, or command results.
        Note: Variables can be viewed with "pv" command and filtered with patterns (e.g., pv $table).
        """,
}
TROUBLESHOOTING_PROCEDURES = {
    "5.4 Common RNC Iub Integration Problems": """
        When trying to integrate a new RBS, some data mismatch might cause the Iub, Cell, or Channels not to come up.
        
        Things to check are the values of:
        • Transmission
        • AAL2 Addresses
        • VCI values
        • localCellId
        
        Troubleshooting Steps:
        
        1. Take a print of all MOs related to the Iub and check that the vci values match on both sides, check if any related MOs are down:
           lk iublink=<iub>             # In RNC
           lk iub=<iub>                 # In RBS
        
        2. Find out the Aal2Ap used by that Iublink in RNC:
           lk iublink=<iub>
        
        3. Check that the AAL2 addresses match on all sides:
           get aal2routingcase=<rbsroutingcase>  # In RNC and RXI
           get aal2sp=1                          # In RBS and RXI
        
        4. Check that the AAL2 path id's match on both sides:
           get aal2pathvcctp=<pathname> pathid   # In RNC, RBS, and RXI if applicable
        
        5. Check that the aal2 continuitycheck match on both sides:
           get aal2pathvcctp=<pathname> continu  # In RNC, RBS, and RXI if applicable
        
        6. Check that localcellid match on both sides:
           get cell=<cell> local                 # In RBS and RNC
        
        7. Perform a loopback test on all VCIs of that iub, to see if transmission is ok:
           lacc atmport=<port>,vpltp=<vp>,vpctp=1,vcl eteloopback
        
        8. Check RNC/RBS alarms:
           al
        
        9. Check RNC devices are ok:
           std
        
        10. Check Cell error code, cellbarred, actor info, etc.:
            ced
            tgc/tgd                              # Type "h tg" for info
        
        11. Check RNC/RBS general state, look for potential HW/SW faults:
            dcgm
        
        12. Check all cross-connects are ok:
            stc                                  # Mainly in RXI/MGW
        
        13. Find out the module MP that is handling the site and check if there are some errors:
            get iublink= module
            lh modXX te log read
            # To restart the module MP, you can use the command "acc modXX restart"
        
        Example workflow for troubleshooting Iub integration:
        # Check Iub link status on both sides
        lk iublink=iub-123               # In RNC
        lk iub=iub-123                   # In RBS
        
        # Verify AAL2 configuration
        get aal2routingcase=rbs123
        get aal2sp=1
        get aal2pathvcctp=path123 pathid
        get aal2pathvcctp=path123 continu
        
        # Verify cell configuration
        get cell=30456 local
        
        # Test transmission
        lacc atmport=ms-24-1,vpltp=vp1,vpctp=1,vcl eteloopback
        
        # Check alarms and state
        al
        std
        ced
        dcgm
        
        # Check module handling the site
        get iublink=iub-123 module
        lh mod12 te log read
        """,
}

YANG_MODE = {
    "9.4 Yang Mode for Cloud-RAN": """
        Connect to Cloud-RAN nodes via NETCONF/YANG over SSH/TLS
        Supported interfaces: YANG
        
        Connection:
        moshell -z gnb1,gnb2,gnb3        # Connect to multiple nodes
        moshell -z gnb1                  # Connect to single node
        
        Connection Methods:
        1. SSH/SFTP (default: use_tls=0, use_ftps=0)
           - Credentials: yang_username / yang_password in ipdatabase or moshellrc
           - If unspecified: prompted in terminal
        
        2. TLS/FTPES (use_tls=21 or 31, use_ftps=1)
           - use_tls=21 (moshell): clientpem, capem, keypem, keypass
           - use_tls=31 (AMOS): ca_credential, ca_rootpem, ca_password
        
        ipdatabase Examples:
        gnb1 10.49.20.147 x yang_username=expert,yang_password=expert01
        gnb2 10.49.20.148 x use_tls=21,use_ftps=1,clientpem=$HOME/keys/tlsnetconf.cert,capem=$HOME/keys/tlsnetconfCA.pem,keypem=$HOME/keys/tlsnetconf.key,keypass=secret
        
        Supported Commands:
        - MO loading: lt all, ltc all, lt <motype>, ltc <motype>
        - MO operations: mom, momt, pmom, pr, get, kget, hget, st, ma, mr, mp, cr, set, del, acc, u+/u-/u!, gm
        - Scripts: run, run1 (command files)
        - NETCONF: netconf command (type 'h netconf' for info)
        - Offline: modump.zip or dcgm.zip (dcgk/dcgm)
        - PM: pmom/emom/pst/pgets/pbl/pdeb/pdel (single/multi-mode)
        - PM single-mode: pcr/pset/pmx/pmxe/pmr/pget/hpget/pdiff/hpdiff/pmxet
        - COLI: lh, lhsh (type 'bp all' or 'lhlist' for boards, 'cmds' for commands)
        - Alarms: al (single/multi-mode)
        - Misc: gpg (decrypt ESI files in dcgm.zip)
        
        MO LDN Format:
        - Prefixed with "Me=<nodename>" to distinguish nodes in multi-node sessions
        - Used even in single-node sessions
        
        Loading MOs:
        lt all              # Load all MOs
        ltc all             # Load all MOs (alternative method, try both for speed)
        lt nrcelldu         # Load all NRCellDU instances
        ltc gnbdufunction   # Load GNBDUFunction and all children
        
        Multi-node Support:
        - Simultaneous connection to nodes with same IP but different ports: NOT supported
        - NETCONF interface: multi-node supported
        - SFTP/FTPES interface: single-node only
        - Passwords: store encrypted with 'encpw' command
        - Offline mode: dcgk supports multi-node dumps
        
        Dependencies:
        - Java 17 or higher required
        - Install from Azul Zulu or Ericsson Company Portal
        - Add to ~/.moshellrc: java=$HOME/jdk-xxx/bin/java
        
        Notes:
        - smart_yangcli=1: auto-detect YANG mode for single node (no -z needed)
        - Connecting to same IP with different NETCONF ports: not supported
        - COLI configuration: see CPI https://cloudrandoc.ericsson.net/cloud-ran/distributed-unit/latest/deployment/install/prepare-values-file/prepare-values-file-for-mid-band/
        
        Examples:
        moshell -z gnb1,gnb2                # Connect to 2 nodes
        moshell -z 10.49.20.147             # Connect by IP
        lt all                              # Load all MOs
        get Me=gnb1,GNBDUFunction=1         # Get MO from specific node
        st Me=gnb1                          # Check state of all MOs in gnb1
        dcgk                                # Collect MO dump (multi-node supported)
        al                                  # Show alarms (multi-node)
        lh mp vii                           # Run COLI on mp boards
        """,
}
