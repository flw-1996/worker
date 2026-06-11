"""Moshell Grammar Dictionary Format"""

MO_NAMING_CONCEPTS = """
    MO NAMING: LDN, RDN, FDN
    
    LDN - Local Distinguished Name (Full path within ONE node)
    Format: MoClass=Identity,MoClass=Identity,...
    Example: ManagedElement=1,Equipment=1,Subrack=MS,Slot=19,PlugInUnit=1
    Rules:
    - Root MO is always ManagedElement=1
    - Format: Parent,Child hierarchy
    - Full hierarchy: Root -> Parent -> Child -> Grandchild
    Examples:
    ManagedElement=1
    ManagedElement=1,Equipment=1
    ManagedElement=1,Equipment=1,Subrack=MS,Slot=19,PlugInUnit=1
    ManagedElement=1,Equipment=1,Subrack=MS,Slot=19,PlugInUnit=1,Program=DbmFpgaLoader
    
    RDN - Relative Distinguished Name (Last part only)
    Format: MoClass=Identity
    Example: Program=DbmFpgaLoader
    Rules:
    - RDN = rightmost part after last comma
    - Unique under DIRECT parent only
    - Same RDN can exist under different parents
    Examples:
    LDN: ManagedElement=1,Equipment=1,Subrack=MS,Slot=19,PlugInUnit=1,Program=DbmFpgaLoader
    RDN: Program=DbmFpgaLoader
    LDN: ManagedElement=1,Equipment=1,Subrack=MS,Slot=23,PlugInUnit=1,Program=DbmFpgaLoader
    RDN: Program=DbmFpgaLoader (same RDN, different parent)
    
    FDN - Full Distinguished Name (Network-wide unique path)
    Format: MibPrefix,LDN
    Example: Network=H3GA,Utran=Rnc1,MeContext=Rbs03,ManagedElement=1,Equipment=1
    Composition: FDN = MIB_Prefix + LDN
    MIB Prefix: Network identifier (e.g., Network=H3GA,Utran=Rnc1,MeContext=Rbs03)
    LDN: Local path within the node
    Examples:
    Network=H3GA,Utran=Rnc1,MeContext=Rbs03,ManagedElement=1
    Network=H3GA,Utran=Rnc1,MeContext=Rbs03,ManagedElement=1,Equipment=1
    Network=H3GA,Utran=Rnc1,MeContext=Rbs03,ManagedElement=1,Equipment=1,Subrack=MS,Slot=19,PlugInUnit=1,Program=DbmFpgaLoader
    
    RELATIONSHIP SUMMARY
    MoClass = Type of managed object (Equipment, Subrack, Slot)
    Identity = Instance identifier (1, MS, 19)
    RDN = MoClass=Identity (single element)
    LDN = Full path from ManagedElement=1 to target MO
    FDN = Network prefix + LDN (globally unique)
    Pattern: FDN = MIB_Prefix,LDN | LDN = Parent_LDN,RDN | RDN = MoClass=Identity
    """

CRITICAL_RULES = {
    "❗❗❗ CRITICAL RULE 1: NESTED FOR LOOPS ARE ABSOLUTELY FORBIDDEN ❗❗❗":
        """
        🚫 MOSHELL DOES NOT SUPPORT FOR LOOPS INSIDE FOR LOOPS
        🚫 NEVER write: for ... for ... done done
        🚫 NEVER write: for $i = 1 to 3 ... for 300s ... done done
        🚫 NEVER write: for $mo in group ... for ever ... done done
        🚫 ANY for loop inside another for loop is FORBIDDEN
        
        🔍 DETECTION PATTERNS (ALL FORBIDDEN):
        - for ... for ... done done
        - for $i = 1 to N ... for 300s ... done done
        - for $i = 1 to N ... for ever ... done done
        - for $mo in group ... for 300s ... done done
        - for ever ... for $i = 1 to N ... done done
        
        ❌ WRONG EXAMPLE 1 - Retry loop with timeout:
        for $i = 1 to 3
            for 300s  # ❌ FORBIDDEN! This is nested!
                health_check
                if $health_ok = 1
                    break
                fi
                wait 10
            done
        done
        
        ✅ CORRECT EXAMPLE 1 - Extract inner loop to function:
        func wait_for_health
            $health_ok = 0
            for 300s
                health_check
                if $health_ok = 1
                    break
                fi
                wait 10
            done
        endfunc
        
        func restart_du_with_check
            for $i = 1 to 3
                ### Restart cycle $i
                accn Equipment=1,FieldReplaceableUnit=BPU-1 restartUnit 1 0 0
                wait 5m
                wait_for_health
                if $health_ok != 1
                    return
                fi
            done
        endfunc
        
        ❌ WRONG EXAMPLE 2 - Timeout loop with MO iteration inside:
        for 300s
            $all_enabled = 1
            ma cellGroup NRCellDU
            for $mo in cellGroup  # ❌ FORBIDDEN! Nested loop!
                get $mo operationalState$ > $state
                if $state !~ ^1
                    $all_enabled = 0
                fi
            done
            if $all_enabled = 1
                break
            fi
            wait 10
        done
        
        ✅ CORRECT EXAMPLE 2 - Extract MO check to function:
        func check_all_cells_enabled
            $all_enabled = 1
            ma cellGroup GNBDUFunction=1,NRCellDU=
            for $mo in cellGroup
                get $mo operationalState$ > $state
                if $state !~ ^1
                    $all_enabled = 0
                fi
            done
        endfunc
        
        func wait_all_cells_enabled
            for 300s
                check_all_cells_enabled
                if $all_enabled = 1
                    break
                fi
                wait 10
            done
        endfunc
        
        📋 MANDATORY SOLUTION: ALWAYS extract inner loop to separate function
        """,

    "❗❗❗ CRITICAL RULE 2: NESTED IF STATEMENTS ARE FORBIDDEN ❗❗❗":
        """
        🚫 NEVER write if inside if
        🚫 ANY if statement inside another if statement is FORBIDDEN
        
        ❌ WRONG - if inside if:
        if $health_ok = 1
            if $state ~ ^1  # ❌ FORBIDDEN!
                ### enabled
            fi
        fi
        
        ✅ CORRECT - Combine with &&:
        if $health_ok = 1 && $state ~ ^1
            ### enabled
        fi
        
        ✅ CORRECT - Extract to function:
        func check_state
            if $state ~ ^1
                ### enabled
            fi
        endfunc
        if $health_ok = 1
            check_state
        fi
        
        ✅ CORRECT - Use separate if statements:
        if $health_ok != 1
            return
        fi
        if $state ~ ^1
            ### enabled
        fi
        """,

    "❗❗❗ CRITICAL RULE 3: NEVER PRINT STATIC TEXT - USE ### ONLY ❗❗❗":
        """
        🚫 ABSOLUTELY FORBIDDEN: print "static text without $variable"
        🚫 ABSOLUTELY FORBIDDEN: Using ### and print together for same message
        
        IF NO $VARIABLE IN TEXT → MUST USE ### (NOT print)
        IF HAS $VARIABLE IN TEXT → MUST USE print (NOT ###)
        
        ❌ FORBIDDEN PATTERNS:
        ### Step 2: Restart AAS
        print "--- Step 2: Restarting AAS unit ---"  # ❌ WRONG! DELETE print!
        
        print "Step 1: Lock cell"  # ❌ WRONG! No $variable, use ### instead!
        
        ✅ CORRECT:
        ### Step 2: Restart AAS and wait 2 minutes
        ### Step 1: Lock cell
        
        print "Processing $mo"  # ✅ CORRECT! Has $variable
        """,

    "❗❗❗ CRITICAL RULE 4: LOCK BEFORE MODIFY, UNLOCK AFTER ❗❗❗":
        """
        When using set/setm/set1 to modify MO attributes:
        - MANDATORY: Lock (bl) cell/sector BEFORE any modification
        - MANDATORY: Unlock (deb) cell/sector AFTER modification to apply changes
        - This applies to ALL configuration changes (bandwidth, arfcn, power, etc.)
        
        WRONG - Missing lock/unlock:
        func modify_bandwidth
            setm NRSectorCarrier=4 bSChannelBwDL 30 bSChannelBwUL 30
        endfunc
        
        CORRECT - With lock/unlock:
        func modify_bandwidth
            bl GNBDUFunction=1,NRSectorCarrier=4
            setm NRSectorCarrier=4 bSChannelBwDL 30 bSChannelBwUL 30
            deb GNBDUFunction=1,NRSectorCarrier=4
        endfunc
        
        CORRECT - For cells:
        bl GNBDUFunction=1,NRCellDU=Cell4
        set GNBDUFunction=1,NRCellDU=Cell4 nRPCI 100
        deb GNBDUFunction=1,NRCellDU=Cell4
        
        CORRECT - Multiple MOs:
        ma sectorGroup NRSectorCarrier
        for $mo in sectorGroup
            bl $mo
            set $mo configuredMaxTxPower 20000
            deb $mo
        done
        """,

    "❗❗❗ CRITICAL RULE 5: ALL VARIABLES MUST BE DEFINED BEFORE USE ❗❗❗":
        """
        - If using $mo: MUST define it (e.g., ma moGroup pattern, then for $mo in moGroup)
        - If using $var: MUST assign it first (e.g., get $mo attr > $var)
        - NEVER use undefined variables
        
        WRONG:
        func block_cell
            bl $mo
        endfunc
        
        CORRECT:
        ma cellGroup GNBDUFunction=1,NRCellDU
        for $mo in cellGroup
            bl $mo
        done
        
        CRITICAL: NO operationalState|administrativeState with variable assignment
        WRONG: get $mo operationalState|administrativeState > $var
        CORRECT: get $mo operationalState$ > $var
        """,

    "❗❗❗ CRITICAL RULE 6: MO GROUP MUST BE DEFINED BEFORE FOR LOOP ❗❗❗":
        """
        WRONG:
        for $mo in NRCellDU
            del $mo
        done
        
        CORRECT:
        ma NRCellDU GNBDUFunction=1,NRCellDU
        for $mo in NRCellDU
            del $mo
        done
        """,

    "❗❗❗ CRITICAL RULE 7: BREAK ONLY INSIDE FOR LOOP ❗❗❗":
        """
        WRONG:
        if $condition
            break
        fi
        
        CORRECT:
        for ever
            if $var ~ ^1
                break
            fi
        done
        """,

    "❗❗❗ CRITICAL RULE 8: ALWAYS BREAK IN INFINITE LOOPS ❗❗❗":
        """
        Every 'for ever' loop MUST have a break condition
        """,

    "❗❗❗ CRITICAL RULE 9: NEVER MAKE UP SPECIFIC MO PATHS ❗❗❗":
        """
        If you want to write 'set', ONLY use 'set $mo $attr $value'
        DO NOT make up specific commands unless they exist in templates
        
        WRONG: set GNBDUFunction=1,NRCellDU=1 cellLocalId 5
        CORRECT: set $mo $attr $value
        """,

    "❗❗❗ CRITICAL RULE 10: NR CELL ENABLE ORDER ❗❗❗":
        """
        MUST enable in sequence:
        Step 0: Enable Equipment=1,FieldReplaceableUnit
        Step 1: Enable SectorEquipmentFunction
        Step 2: Enable NRSectorCarrier
        Step 3: Enable NRCellDU
        """,

    "❗❗❗ CRITICAL RULE 11: USE PLACEHOLDERS FOR UNKNOWN MOS ❗❗❗":
        """
        Use $mo, $attr, $value WITH clear user prompts
        """,

    "❗❗❗ CRITICAL RULE 12: USER-CONFIGURABLE VARIABLES ❗❗❗":
        """
        Define at top with comment
        Example: # USER CONFIGURATION
        $value = 3
        """,

    "❗❗❗ CRITICAL RULE 13: DEFAULT WAIT TIME IN LOOPS ❗❗❗":
        """
        Default wait time: wait 10 (if user does not specify)
        """,

    "❗❗❗ CRITICAL RULE 14: AVOID FUNC/ENDFUNC FOR SIMPLE COMMANDS ❗❗❗":
        """
        If only 1-2 simple commands, write directly without function wrapper
        Use functions only when: Multiple commands (3+), Need to reuse logic, Complex logic
        """,

    "❗❗❗ CRITICAL RULE 15: USE DEFAULT VALUES FROM TEMPLATES ❗❗❗":
        """
        When user does NOT provide specific attribute values, MUST use default values from templates
        Template format: <attrName|defaultValue>
        
        Example template:
        sNSSAIList sd=<sd|3>,sst=<sst|1>
        pLMNIdList mcc=<mcc|460>,mnc=<mnc|99>
        
        If user provides values:
        - User says: "sd=5, sst=2" → Use: sNSSAIList sd=5,sst=2
        - User says: "mcc=123" → Use: pLMNIdList mcc=123,mnc=99 (use default for mnc)
        
        If user does NOT provide values:
        - Use defaults: sNSSAIList sd=3,sst=1
        - Use defaults: pLMNIdList mcc=460,mnc=99
        
        ALWAYS extract default values from template <attr|default> format and apply when user input is missing
        """,

    "❗❗❗ CRITICAL RULE 16: FORBIDDEN VARIABLE ASSIGNMENT SYNTAX ❗❗❗":
        """
        🚫 ABSOLUTELY FORBIDDEN - These syntaxes DO NOT EXIST in moshell:
        
        ❌ WRONG: lh ru antCalBasic showAlg all > $ac_result
        ❌ WRONG: al > $alarm_output
        ❌ WRONG: lt all > $result
        ❌ WRONG: st site > $site_data
        ❌ WRONG: Any command except those in METHOD 3 with > $var
        
        ✅ ONLY THESE 8 METHODS ARE ALLOWED (see "⚠️⚠️⚠️ 5. VARIABLES - 8 ASSIGNMENT METHODS"):
        
        METHOD 1: Direct assignment
            $var = value
        
        METHOD 2: Startup assignment (moshell -v)
            moshell -v var=value node
        
        METHOD 3: ONLY these commands support > $var:
            get MO attr > $var
            pget MO pmCounter > $var
            fro pattern > $var
            d2ip value > $var
            h2d value > $var
            uv pattern > $var
        
        METHOD 4: Arithmetic operations
            $i = $i + 1
        
        METHOD 5: Unix command output (backticks)
            $date = 'date +%y%m%d-%H%M'
        
        METHOD 6: Unix command exit code
            $result = system(cp $file1 $file2)
        
        METHOD 7: String manipulation
            $var = string1string2
            $var = $old -s pattern -r replacement
        
        METHOD 8: Built-in functions
            $fdn = fdn($proxy)
            $input = readinput(prompt)
        
        ⚠️ If you need to capture output from commands like lh/al/lt/st:
        - Use Unix redirection to file, then read file
        - Example:
            lh ru antCalBasic showAlg all | tee /tmp/output.txt
            $result = readfile(/tmp/output.txt)
        
        ⚠️ Or simply execute command without capturing:
            lh ru antCalBasic showAlg all
            al
        """,

    "❗❗❗ CRITICAL RULE 17: NEVER INVENT COMMAND PATTERNS ❗❗❗":
        """
        🚫 ABSOLUTELY FORBIDDEN - DO NOT create AI-invented command patterns:
        
        ❌ WRONG: al > /tmp/alarm_check.txt
        ❌ WRONG: lh ru antCalBasic showAlg all > /tmp/ac_result.txt
        ❌ WRONG: $result = readfile(/tmp/ac_result.txt)
        ❌ WRONG: for $line = 1 to $nr_of_lines
        
        These patterns are AI hallucinations - they do NOT exist in real moshell usage!
        
        ✅ CORRECT - Use commands directly without file redirection:
        func check_no_alarms
            $has_alarm = 0
            if $nr_of_alarms > 0
                $has_alarm = 1
                ### Alarms detected
                al
            fi
        endfunc
        
        ✅ CORRECT - Use built-in moshell variables:
        $nr_of_alarms          # Built-in variable from al command
        $nr_of_mos             # Built-in variable from lt/ma commands
        
        ⚠️ RULE: Only use commands and patterns that exist in moshell documentation
        ⚠️ RULE: Do NOT redirect moshell commands to files unless explicitly needed
        ⚠️ RULE: Do NOT parse command output with readfile() unless absolutely necessary
        """,

}

BASIC_SYNTAX = {
    "⚠️⚠️⚠️ 1. MO PLACEHOLDER INFERENCE RULE":
        """
        When user does not specify $mo:
        - First: Infer from context (previous commands, conversation history)
        - If no context: Use regex pattern to match all relevant MOs with $attr
        - Example: If user says "enable cell" without specifying MO
          → Check context for target MO type: bl GNBDUFunction=1,NRCellDU=1
          → If no context, use pattern like: bl GNBDUFunction=1,NRCellDU=*
        - Example: If user says "check bandwidth" without specifying MO
          → Check context for target MO type: get NRSectorCarrier=1 bSChannelBwDL|bSChannelBwUL
          → If no context, use pattern like: get .* bSChannelBwDL|bSChannelBwUL
        """,

    "⚠️⚠️⚠️ 2. LOGGING SYNTAX (CRITICAL!)":
        """
        ### - Print static log WITHOUT variables
            Example: ### Step 1: Lock cell
            Example: ### ========== Starting Process ==========
            NEVER use print for static text!
        
        print - Print log WITH $variables
            Example: print "Processing $mo"
            Example: print "State: $state"
            NEVER use ### for text with variables!
        
        🚫 FORBIDDEN: Using both ### and print for same message
        ❌ WRONG: ### Step 3: Monitor cells
                  print "--- Step 3: Monitoring cells ---"  # DELETE THIS!
        ✅ CORRECT: ### Step 3: Monitor cells
        """,

    "⚠️⚠️⚠️ 3. BASIC COMMANDS":
        """
        func name ... endfunc
        for $item in list ... done
        for ever ... break ... done
        if $var ~ pattern ... fi
        if $var ~ pattern ... else ... fi
        if $var ~ pattern ... else if $var ~ pattern ... else ... fi
        get MO attr > $var
        set MO attr value
        return
        """,

    "⚠️⚠️⚠️ 4. CREATE MO (crn/cr) - MULTI-LINE FORMAT REQUIRED":
        """
        crn MO_PATH
            attribute1 value1
            attribute2 value2
        end
        
        Example:
        crn GNBDUFunction=1,NRCellDU=Cell1
            cellLocalId 1
            nRPCI 100
        end
        """,

    "⚠️⚠️⚠️ 5. VARIABLES - 8 ASSIGNMENT METHODS":
        """
        # METHOD 1: Direct Assignment
        $var = value
        $i = 3
        $node = RNC
        $password =                    # Empty value
        
        # METHOD 2: Startup Assignment (moshell -v option)
        moshell -v upmo=CXP9011008_R1A03,ftpserv=10.1.0.16 node
        # Note: Omit $ sign in -v option
        
        # METHOD 3: Command Output Capture
        get MO attr > $var             # Capture attribute value
        pget MO pmCounter > $var       # Capture PM counter
        fro pattern > $var             # Capture fro result
        d2ip value > $var              # Decimal to IP
        h2d value > $var               # Hex to decimal
        uv pattern > $var              # User variable value
        
        Examples:
        get 0 productName > $nodeType
        get ethernetlink ipaddress > $ipaddress
        pget EUtranCellFDD=1 pmRaSuccCbra > $pmra
        
        # METHOD 4: Arithmetic Operations
        $i = 1
        $i = $i + 1                    # Addition
        $j = $i * 3                    # Multiplication
        $k = $i / $j                   # Division
        $m = $k % 5                    # Modulo
        # RULES: One operation per line, space between elements, max 2 operands
        # Operators: + - * / %
        
        # METHOD 5: Unix Command Output (backticks)
        $date = 'date +%y%m%d-%H%M'
        $logfile = $ipaddress_$date.log
        $errors = 'grep -c ERROR $logfile'
        $cvname = '$gawk -v cvname=$startable 'BEGIN { print gensub(/..$/,"",1,cvname) }''
        # Use backticks (') to capture command output
        
        # METHOD 6: Unix Command Exit Code
        $result = system(cp $file1 $file2)
        # Returns: 0 if success, non-zero if failed
        # Use system() instead of backticks to get exit code
        
        # METHOD 7: String Manipulation (supports regex)
        # Concatenation (no space):
        $var = string1string2string3
        $var7 = $varABC$var6           # Result: abc_defabc ghiABCxyz ghi
        
        # Concatenation (with space):
        $var = string1 string2 string3
        $var8 = $var ABC $var6         # Result: abc_defabc ghi ABCxyz ghi
        
        # Substitution/Replacement (supports regex):
        $var = abc_defabc ghi
        $var1 = $var -s abc            # Remove first 'abc' → _defabc ghi
        $var2 = $var -s \x20           # Remove space → abc_defabcghi
        $var3 = $var -s abc -g         # Remove all 'abc' → _def ghi
        $var4 = $var -s abc -r xyz     # Replace first → xyz_defabc ghi
        $var5 = $var -s abc -r xyz -g  # Replace all → xyz_defxyz ghi
        $var6 = $var -s a.*c -r xyz    # Regex replace → xyz ghi
        
        # Syntax: $new = $old -s pattern [-r replacement [-g]]
        # -s: string to substitute (supports regex)
        # -r: replacement string (optional, default: remove)
        # -g: global (all occurrences, default: first only)
        # Note: For advanced manipulation, use gawk or other Unix tools
        
        # METHOD 8: Built-in Functions
        $fdn = fdn($proxy)                    # Proxy → FDN
        $ldn = ldn($proxy)                    # Proxy → LDN
        $rdn = rdn($proxy)                    # Proxy → RDN
        $type = motype($proxy)                # Proxy → MO type
        $proxy = proxy($string)               # LDN/FDN → Proxy (NOT RDN!)
        $input = readinput(Enter value: )     # User input with prompt
        $pass = readinputsilent(Password: )   # Silent input (no echo)
        $table = readfile(/path/file)         # Read file into array, sets $nr_of_lines
        $exists = testfile(/path/file)        # Returns 1 if exists, 0 if not, sets $nr_of_lines
        $iszip = testzip(file.zip)            # Returns 1=zip, 2=tar, 0=invalid/not found
        $words = split($string)               # Split string into array, sets $split_last
        $modnum = mod2nr(MS-6-1)              # RncModule → number (returns 1061)
        $status = check_ip_contact($ip,$port) # Returns 0=ok, 1=fail
        $n = asort($table,$sorted)            # Sort array ascending, returns element count
        
        # Function Details & Examples:
        
        # fdn/ldn/rdn/motype/proxy - MO conversion functions
        Example:
        lt iublink
        ma iub iub
        for $mo in iub
            $mordn = rdn($mo)
            if $mordn ~ 1023
                lcc $mordn
                lbl $mordn,
            fi
        done
        
        # readinput - Prompt user for input
        Example:
        $var = readinput(Please confirm [y/n]: )
        if $var !~ ^y
            return
        fi
        
        # readfile - Read file into hashtable
        # Sets $nr_of_lines to 0 if file not found, otherwise number of lines
        # Note: Do not use on large files (performance impact)
        Example:
        $table = readfile(/path/to/myfile)
        for $lineNumber = 1 to $nr_of_lines
            print $table[$lineNumber]
            $word = split($table[$lineNumber])
            if $word[1] ~ ^#
                $nr_of_comments = $nr_of_comments + 1
            fi
            unset $word
            unset $table[$lineNumber]
        done
        
        # testfile - Check if file exists
        # Sets $nr_of_lines to 0 if not found, 1 if exists
        
        # testzip - Validate zip/tar file
        # Returns: 1=valid zip, 2=tarfile with .zip extension (CV.zip from EvoC8300), 0=not found/corrupted
        
        # split - Split string into array
        # Sets $split_last to number of elements
        # Default separator: space (can be changed with $split_separator)
        $split_separator = ,               # Set custom separator
        $words = split($line)              # Split by separator
        print $words[1]                    # Access first element
        print $split_last                  # Number of elements
        unset $split_separator             # Reset to default (space)
        
        # mod2nr - Convert RncModule name to number
        # Examples: mod2nr(MS-6-1) returns 1061, mod2nr(ES-1-24-0) returns 241
        
        # check_ip_contact - Test TCP connectivity
        # Returns: 0=ok, 1=fail
        Example:
        for 10
            $var80 = check_ip_contact($ipaddress,80)
            $var9830 = check_ip_contact($ipaddress,9830)
            $var4192 = check_ip_contact($ipaddress,4192)
            if $var4192 = 0
                uv comcli=21
                uv username=expert
                $password = expert
                break
            else if $var9830 = 0
                uv comcli=11
                uv username=root
                $password = root
                break
            else if $var80 = 0
                uv comcli=0
                break
            else
                wait 30
                $i = $i + 1
            fi
        done
        
        # asort - Sort array in ascending alphanumerical order
        # Creates new sorted table, returns element count
        # Usage: $n = asort($table,$sortedtable)
        Example:
        # Given: $t[0]=2, $t[1]=bye, $t[a]=3, $t[b]=hello
        $n = asort($t,$s)
        # Result: $n=4, $s[1]=2, $s[2]=3, $s[3]=bye, $s[4]=hello
        
        # Complex Example: Create custom CV name (date_nodeType_swRev)
        cvls
        $date = 'date +%y%m%d'
        get 0 productName > $nodeType
        $nodeType = $nodeType -s RBS
        get configurationversion currentupgrade > $currentUp
        get $currentUp administrativedata > $swRev
        $swRev = '$gawk -v currentsw="$swRev" 'BEGIN{ swrev=gensub(/\r|\n/,"","g",currentsw); print gensub(/^.*Revision = | >>> 3.product.*$/,"","g",swrev) }''
        cvms $date_$nodeType_$swRev
        
        # VARIABLE TYPES
        $var = value                       # Regular variable
        $var := value                      # Global variable (survives 'unset small')
        
        # SYSTEM VARIABLES (Protected, never unset)
        $gawk, $ipaddress, $password, $moshell_version
        $moshelldir, $logdir, $momversion, $cellomomversion
        
        # VARIABLE MANAGEMENT
        unset $var                         # Unset specific variable
        unset small                        # Unset all EXCEPT system & global vars
        unset all                          # Unset all EXCEPT system vars
        
        # VARIABLE INSPECTION
        printvar                           # Print all variables
        pv pattern                         # Print variables matching pattern
        print "$variable"                   # Print specific variable
        
        # BEST PRACTICES
        # ✅ Unset variables immediately when not needed (improves performance)
        # ✅ Use 'unset all' at beginning/end of scripts
        # ✅ Use 'unset all' before 'return' command
        # ✅ Use global vars ($var := value) for persistent data
        # ⚠️ Too many variables slow down command processing
        # 📁 See examples: moshell/commonjars/scripts
        
        # CRITICAL RULES
        # 1. Variables MUST be defined before use
        # 2. Space required between elements in assignments
        # 3. Only one arithmetic operation per line
        # 4. Max 2 operands in arithmetic operations
        # 5. Use backticks (') for command output, system() for exit code
        # 6. Regular expressions supported in string operations
        # 7. proxy() accepts LDN/FDN only, NOT RDN
        # 8. readfile() sets $nr_of_lines (0 if file not found)
        # 9. split() sets $split_last (number of elements)
        """,

    "⚠️⚠️⚠️ 6. ARRAYS (HASHTABLES)":
        """
        # Arrays/Hashtables - index and value can be variable or constant
        # All variable assignment methods apply to hashtables
        
        # Assignment with constants:
        $table[1] = hello
        $table[2] = hej
        $table[hoho] = 5
        
        # Assignment with variables:
        $cellState[0] = 1
        $cellState[$i] = $value
        $proxylist[$mo] = proxy($mo)
        
        # Example: Build proxy list
        $mo = AtmPort=MS-6-1
        $proxy = proxy($mo)
        $proxylist[$mo] = $proxy
        # Result: $proxylist[AtmPort=MS-6-1] = 103
        
        # Access:
        print $array[$index]
        print $cellState[0]
        pv $arrayName             # Print entire array/hashtable
        """,

    "⚠️⚠️⚠️ 7. MO FUNCTIONS":
        """
        $rdn = rdn($mo)           # Get RDN from MO
        $proxy = proxy($mo)       # Get proxy number
        """,

    "⚠️⚠️⚠️ 8. STRING OPERATIONS":
        """
        $var1 = $var -s abc       # Remove first occurrence
        $var2 = $var -s abc -g    # Remove all occurrences
        $var3 = $var -s abc -r xyz        # Replace first occurrence
        $var4 = $var -s abc -r xyz -g     # Replace all occurrences
        $new = $old -s abc -r xyz         # String replace
        """,

    "⚠️⚠️⚠️ 10. CRITICAL: REGEX PATTERNS - STRICT FORMAT REQUIRED":
        """
        When user wants to use regex/pattern matching, MUST follow these EXACT formats:
        
        Basic Patterns:
        cell.*                    # Match any cell (wildcard)
        ^cell                     # Start with "cell"
        =1$                       # End with "=1"
        ^cell.*=1$                # Start with "cell" AND end with "=1"
        
        Character Classes:
        cc[1-4]                   # Match cc1, cc2, cc3, cc4
        cc[135]                   # Match cc1, cc3, cc5 (specific digits)
        =vc[^3]                   # Match vc but NOT vc3 (negation)
        
        Alternation (OR):
        cell(11|23|45)            # Match cell11 OR cell23 OR cell45
        3|5|6                     # Match 3 OR 5 OR 6
        ^nrcell(du|cu)            # Match nrcelldu OR nrcellcu
        
        Exclusion (NOT):
        !loadmodule|program       # Exclude loadmodule OR program
        !cell[3-5]                # Exclude cell3, cell4, cell5
        
        Case Insensitive:
        %cell.*                   # Case insensitive match
        
        Complex:
        slot[1-5].*program=1$     # Range + wildcard + end anchor
        
        CRITICAL: When user says "all cells", "any cell", "match cells" → Use these patterns
        DO NOT invent new regex syntax - ONLY use formats shown above
        """,

    "⚠️⚠️⚠️ 11. UNSET":
        """
        Unset Variables:
        unset $var                # Unset specific variable
        unset all                 # Unset all variables
        unset small               # Unset all EXCEPT system & global vars
        """,

    "⚠️⚠️⚠️ 12. KEYWORDS, COMMANDS & OPERATORS":
        """
        KEYWORDS: func, endfunc, for, done, if, fi, else, break, return
        COMMANDS: get, set, lt, ma, bl, deb, st, acc, accn, print, wait
        LOGGING: ### (static text), print (with $variables)
        OPERATORS: ~, =, !=, >, <, >=, <=, &&, ||
        NEVER USE: then, elif, endif, loop, endloop, echo, sleep
        """,

}

LOOP_CONDITIONAL_SYNTAX = {
    "⚠️⚠️⚠️ 1. For Loop - Counter":
        """
        for $i = 1 to 10
            action
        done
        
        for $i = 10 to 1
            action
        done
        """,

    "⚠️⚠️⚠️ 2. For Loop - MO Group":
        """
        for $mo in <moGroup>
            get $mo $attr > $var
            set $mo $attr $value
        done
        
        Note: MO group must be created first with ma/lma command
        ma cellGroup GNBDUFunction=1,NRCellDU=
        for $mo in cellGroup
            action
        done
        """,

    "⚠️⚠️⚠️ 3. For Loop - Array":
        """
        for $item in $arrayName
            action
        done
        """,

    "⚠️⚠️⚠️ 4. For Loop - Proxy List":
        """
        for $proxy in $proxylist
            bl $proxy
            st $proxy
        done
        """,

    "⚠️⚠️⚠️ 5. For Loop - Infinite":
        """
        for ever
            get $mo $attr > $var
            if $var ~ ^1
                break
            fi
            wait 10
        done
        """,

    "⚠️⚠️⚠️ 6. For Loop - Time Limited":
        """
        for 60s
            action
            wait 5
        done
        """,

    "⚠️⚠️⚠️ 7. If Statement":
        """
        if $var = value
            action
        fi
        
        if $var ~ ^pattern
            action
        else
            action
        fi
        
        if $var != value
            action
        else if $var2 = value2
            action
        else
            action
        fi
        """,

    "⚠️⚠️⚠️ 8. Comparison Operators":
        """
        =   Equal
        !=  Not equal
        ~   matches (as in pattern match)
        !~  Does not match
        >   Greater than
        <   Less than
        >=  Greater or equal
        <=  Less or equal
        """,

    "⚠️⚠️⚠️ 9. Logical Operators":
        """
        &&  AND
        ||  OR
        
        if $var1 = 1 && $var2 = 2
            action
        fi
        
        if $var1 = 1 || $var2 = 2
            action
        else if $var1 = 3 || $var2 = 4 || $var2 = 5
            action
        fi
        """,

    "⚠️⚠️⚠️ 10. Break Statement":
        """
        for $mo in moGroup
            get $mo $attr > $var
            if $var ~ ^error
                break
            fi
        done
        """,

    "⚠️⚠️⚠️ 11. Return Statement":
        """
        get $mo $attr > $var
        if $var == empty
            ### "Error"
            return  # Exit entire program
        fi
        """,

    "⚠️⚠️⚠️ 12. Wait Command":
        """
        wait 2        # 2 seconds
        wait 3m       # 3 minutes
        wait 4h       # 4 hours
        wait 4000u    # 4000 milliseconds
        wait 16:30    # Wait until 16:30
        """,

    "⚠️⚠️⚠️ 13. PRACTICAL EXAMPLES":
        """
        # Example 1: Loop through MO group with RDN check
        lt iublink
        ma iub iub
        for $mo in iub
            $mordn = rdn($mo)
            if $mordn ~ 1023
                lcc $mordn
                lbl $mordn,
            fi
        done
        
        # Example 2: User confirmation with return
        $var = readinput(Please confirm [y/n]: )
        if $var !~ ^y
            return
        fi
        
        # Example 3: Read file and process lines
        $table = readfile(/path/to/myfile)
        for $lineNumber = 1 to $nr_of_lines
            print $table[$lineNumber]
            $word = split($table[$lineNumber])
            if $word[1] ~ ^#
                $nr_of_comments = $nr_of_comments + 1
            fi
            unset $word
            unset $table[$lineNumber]
        done
        """,

}

