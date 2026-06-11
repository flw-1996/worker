"""Moshell代码模板库 - 按功能分类的可复用模板"""

MONITORING_TEMPLATES = {
    "check_NR_cell_status": 
        # function definition for checking NR cell state
        """
        func check_cell_status
            st cell
            get GNBDUFunction=1,NRCellDU=1 operationalState
        endfunc
        """,
    
    "check_LTE_cell_status":
        # function definition for checking LTE cell state
        """
        func check_cell_status
            st cell
            get ENodeBFunction=1,EUtranCellFDD=1 operationalState
        endfunc
        """,
    
    "check_AMF_status": 
        # function definition for checking NR AMF state
        """
        func check_AMF_status
            st amf
            get GNBCUCPFunction=1,TermPointToAmf operationalState
        endfunc
        """,
    
    "check_NR_sector_status":
        # function definition for checking NR sector state
        """
        func check_sector_status
            st nrsec
            get GNBDUFunction=1,NRSectorCarrier=1 operationalState
        endfunc
        """,
    
    "check_LTE_sector_status": 
        # function definition for checking LTE sector state
        """
        func check_sector_status
            st SectorCarrier
            get ENodeBFunction=1,SectorCarrier=1 operationalState
        endfunc
        """,
    
    "wait_NR_cell_enable": 
        # function definition for waiting NR cell enable in loop, if enable break, if disabled continue
        """
        func wait_cell_enable
        for ever
            get GNBDUFunction=1,NRCellDU=1 operationalState > $cellstat
            if $cellstat ~ ^1
                break
            else
                wait 10
            fi
        done
        endfunc
        """,
    
    "wait_LTE_cell_enable": 
        # function definition for waiting LTE cell enable in loop, if enable break, if disabled continue
        """
        func wait_cell_enable
        for ever
            get ENodeBFunction=1,EUtranCellFDD=1 operationalState > $cellstat
            if $cellstat ~ ^1
                break
            else
                wait 10
            fi
        done
        endfunc
        """,

    "wait_NR_cell_disable": 
        # function definition for waiting NR cell disable in loop, if disable break, if enable continue
        """
        func wait_cell_enable
        for ever
            get GNBDUFunction=1,NRCellDU=1 operationalState > $cellstat
            if $cellstat ~ 1
                break
            else
                wait 10
            fi
        done
        endfunc
        """,
    
    "wait_LTE_cell_disable": 
         # function definition for waiting LTE cell disable in loop, if disable break, if enable continue
        """
        func wait_cell_enable
        for ever
            get ENodeBFunction=1,EUtranCellFDD=1 operationalState > $cellstat
            if $cellstat ~ 1
                break
            else
                wait 10
            fi
        done
        endfunc
        """,

}

CONFIGURATION_TEMPLATES = {
    "lock_cell": 
        # function definition for lockiong/blocking LTE cell
        """
        func lock_cell
            bl EUtranCellFDD=$cell_id
        endfunc
        """,
    
    "unlock_cell": 
        # function definition for unlockiong/deblocking LTE cell
        """
        func unlock_cell
            deb EUtranCellFDD=$cell_id
        endfunc
        """
}

TROUBLESHOOTING_TEMPLATES = {
}

# 批量操作模板
BATCH_TEMPLATES = {
    "batch_set": 
        """
        func batch_set
            # 参数: $mo_pattern, $attr, $value
            for $mo in $mo_pattern
                set $mo $attr $value
            done
        endfunc
        """,
    
    "batch_get": 
        """
        func batch_get
            # 参数: $mo_pattern, $attr
            for $mo in $mo_pattern
                get $mo $attr > $result
                print "$mo $attr: $result"
            done
        endfunc
        """
}

ALL_TEMPLATES = {
    **MONITORING_TEMPLATES,
    **CONFIGURATION_TEMPLATES,
    **TROUBLESHOOTING_TEMPLATES,
    **BATCH_TEMPLATES
}

def get_template(template_name: str) -> str:
    return ALL_TEMPLATES.get(template_name, "")

def list_templates_by_category(category: str) -> dict:
    categories = {
        "monitoring": MONITORING_TEMPLATES,
        "configuration": CONFIGURATION_TEMPLATES,
        "troubleshooting": TROUBLESHOOTING_TEMPLATES,
        "batch": BATCH_TEMPLATES
    }
    return categories.get(category.lower(), {})
