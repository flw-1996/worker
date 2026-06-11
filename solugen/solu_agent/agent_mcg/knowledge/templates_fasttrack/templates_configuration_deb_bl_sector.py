
DEB_BL_SECTOR_TEMPLATES = {
    "config_deb_bl_sector": 
        # function: 循环闭塞/解闭扇区和小区(SectorEquipmentFunction/NRSectorCarrier) | Loop block/deblock sector and cells (SectorEquipmentFunction/NRSectorCarrier)
        """
        confbl+
        
        st cell
        st sect
        alt
        bl cell
        bl sect
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        bl GNBDUFunction=1,NRSectorCarrier=1
        bl NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb NodeSupport=1,SectorEquipmentFunction=4432-1
        wait 5
        deb GNBDUFunction=1,NRSectorCarrier=1
        wait 5
        st sect
        alt
        
        
        confbl-
        
        
        
        
        
        """,
}
