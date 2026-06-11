# Tools for tuning PP
# How to Use
## run goLogParse
./run_goLogParse.sh [input_pcapng_file] [output_folder] [ebcom_frame]
Example:
./run_goLogParse.sh /ssd0/realbox_data/huzhou/0920/20240920_P8864_R1_RTN73_realbox_pingfei1_1_100m_4T4R/20240920_P8864_R1_RTN73_realbox_pingfei1_1_100m_4T4R_mln.pcapng output_pcapng ebc0


## run goMergePcap
./run_goMergePcap.sh [input_pcapng_file1] [input_pcapng_file2] [input_pcapng_file3] [output_pcapng_file]
Example:
./run_goMergePcap.sh /ssd0/realbox_data/raco/3ports_1572scenarios/mln_pcapng_0_TB94aX.pcapng /ssd0/realbox_data/raco/3ports_1572scenarios/mln_pcapng_1_HR2fLd.pcapng /ssd0/realbox_data/raco/3ports_1572scenarios/mln_pcapng_2_GF8Lf9.pcapng output.pcapng
