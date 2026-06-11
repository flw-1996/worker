DU_TROUBLESHOOTING_TEMPLATES = {
    "check_DU_alarm": 
        # function: check DU board alarm
        """
        ala
        """,
    "check_rilink_details": 
        # function: check Radio Rilink details
        """
        c2omstat
        """,
    "check_llog_entries": 
        # function: display llog entries in long format
        """
        llog -l
        """,
    "check_DU_connect_RU_num": 
        # function: check current DU connect RU number and list detail
        """
        lhlist
        """,
}
RADIO_TROUBLESHOOTING_TEMPLATES = {
    "check_Radio_SFP_info": 
        # function: check AAS data port sfp info
        """
        lhsh 000100 /fruacc/du/sfpdump 0
        lhsh 000100 /fruacc/du/sfpdump 1
        """,
    "check_llog_entries": 
        # function: display llog entries in long format
        """
        llog -l
        """,
    "check_Radio_HW_basic_info": 
        # function: check Radio hardware basic info
        """
        lh ru par get
        """,
    "read_AAS_te_log": 
        # function: check/read AAS te log
        """
        lh ru te log read
        """,
    "read_AAS_llog": 
        # function: read AAS llog, <number>: number of log entries to read
        """
        lhsh <fruId|fru_2048> llog read -l <number>
        """,
    "read_AAS_elog": 
        # function: check AAS elog
        """
        lhsh <fruId|fru_2048> elog read
        """,
    "read_AAS_hwlog": 
        # function: check AAS hwlog
        """
        lhsh <fruId|fru_2048> hwlog read
        """,
    "check_AAS_alarm": 
        # function: check AAS/Radio alarm
        """
        lh ru fm getfaults detail
        lh ru fm getfaults  
        """,
}