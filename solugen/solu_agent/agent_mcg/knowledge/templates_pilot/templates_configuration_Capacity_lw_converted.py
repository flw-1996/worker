# ==================== 转换后的独立字典 ====================

Config_eutran_lwrealtion = {
    "Config_eutran_lwrealtion":
        # function: configure utran_lwrealtion 
                """
        lw create eutran 1000
        wait 5
        done
        """,
}

Config_nr_lwrealtion = {
    "Config_nr_lwrealtion":
        # function: config nr_lwrealtion
                """
        lw create nr 1000
        wait 5
        done

        """,
}

Config_TermPointToAmf = {
    "Config_TermPointToAmf":
        # function: get nr_lwrealtion
                """
        get . lwNeighborRel$
        """,
}

