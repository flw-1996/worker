
DELETERECREATEALLCELLS_TEMPLATES = {
    "config_deleteRecreateAllCells": 
        # function: 循环删除并重建所有小区 | Loop delete and recreate all cells
        # var1: 循环次数(loop count), var2: 日志开关(1=关闭日志)(log switch, 1=off)
        """
        # The value of $1 and $2 will be changed when running the allCellsRecreate.mos file, so they need to be stored in other variables.
        $var1 = $1
        $var2 = $2
        
        if $var2 != 1
        l+
        fi
        
        
        for $var1
        
        ###### Test case: Delete & Recreate all cells  ######
        # pre-check
        st cell|sec|field
        al
        
        # execute test
        bl cell
        ldel NRCellDU
        ldel EUtranCellFDD
        bl TermPointToMme=1
        ldel TermPointToMme=1
        
        # check
        wait 30
        st cell|sec|field
        al
        
        run /proj/crbs/Rocket/AutomatedNodeTest/selnitstp00080/testCases/helperFiles/allCellsRecreate.mos
        lt all
        
        # start post-check for test case: Delete & Recreate all cells
        wait 90
        st cell|sec|field
        al
        # finish post-check
        
        done
        
        if $var2 != 1
        l-
        fi
        """,
}
