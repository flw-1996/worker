# run
$make
i)The rep uses the specified control port IP and port number
$sudo ./start.sh [Input_pcapng_file1] [Input_pcapng_file2] [Input_pcapng_file3] [Control_IP_PORT]

such:
$sudo ./start.sh /ssd0/bz_realbox_line_200m_cluster5_1111/line_200m_cluster5/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port0.pcapng
                /ssd0/bz_realbox_line_200m_cluster5_1111/line_200m_cluster5/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port1.pcapng
                /ssd0/bz_realbox_line_200m_cluster5_1111/line_200m_cluster5/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port2.pcapng

ii)If no specific values are provided, it will use the default ones, such as 10.163.233.56:5555.
$sudo ./start.sh [Input_pcapng_file1] [Input_pcapng_file2] [Input_pcapng_file3]

such:
$sudo ./start.sh /ssd0/bz_realbox_line_200m_cluster5_1111/line_200m_cluster5/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port0.pcapng
                /ssd0/bz_realbox_line_200m_cluster5_1111/line_200m_cluster5/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port1.pcapng
                /ssd0/bz_realbox_line_200m_cluster5_1111/line_200m_cluster5/line_200m_cluster5-pci26/2024-11-11-11-16-02_line_200m_cluster5-pci26_port2.pcapng
                10.163.233.54:5555

$sudo ./stop.sh