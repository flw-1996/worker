package main

import (
	"encoding/binary"
	"fmt"
	"io"
	"log"
	"os"
	"path/filepath"
	"reflect"
	"strconv"
	"time"
	"unsafe"
	// "regexp"
	// "strings"

	"github.com/google/gopacket"
	"github.com/google/gopacket/layers"
	"github.com/google/gopacket/pcapgo"
	"github.com/schollz/progressbar/v3"
)

type Ebcom_idl_t struct {
	rpt               uint8
	svc               uint8
	ebcom_len         uint16
	seq               uint8
	res               [7]uint8
	ctrl              uint32 // uint8_tctrl+ uint32_t xcep_n_qid : 24
	r                 uint8
	trace             uint8
	signo             uint16
	extraData         uint32
	seqNo             uint32
	msgNo             uint16
	bufferSizeInWords uint16
	sessionId         uint8
	nrOfSegs          uint8
	segIndex          uint8 /* seg index */
	padding           uint8 /* padding */
}
type sensingAllocIndS struct {
	sigNo                uint16 /* Indicating for different control message */
	sfn                  uint16 /* Range: 0~1023 */
	slotNo               uint16 /* Range: 0~19 */
	bbCellIndex          uint16 /* BBM level cell index, range for 3 cells is 0~2 */
	cellCarrierFrequency uint32
	/* Carrier frequency of the cell, unit:kHz */
	scSpacing              uint16 /* Sub carrier spacing, unit:kHz */
	subcarrierNum          uint16 /* Sub carrier number */
	pulseSymNum            uint16 /* Default: 2 */
	startSymbol            uint16 /* Supported value: 1 and 4, starting from 0 */
	txNId                  uint16 /* Represents for sending cell */
	rxNId                  uint16 /* Represents for receiving cell */
	pulseIndex             uint16 /* Range: 0 ~ pulseNum-1 */
	pulseNum               uint16 /* Default: 64, range: 0~1000 */
	pulseInterval          uint16 /* Default: 5, Unit: 0.5ms */
	antNum                 uint16 /* Default:64 */
	isAntennaSpace         uint16 /* Antenna space or SDFT beam space */
	txBeamIndex            uint16 /* Range: 0~255, beamIndex for sensing tx cell */
	minUlGainArpToBbCell32 uint32
	/* Used to calculate dBm power in X86 */
	sensingScanInterval uint16
	/* Possible values: 16, 32, 48, 64, 80, 96 */
	sensingSeqId     uint16 /* Sensing SeqId for MF */
	sensingBandWidth uint16
	/* Bandwidth of sensing signal
	 * 0: full 273 PRB;
	 * 1: first 136 PRB of full bandwidth;
	 * 2: second 136 PRB of full bandwidth */
	sensingZcLenFlag uint16
	/* Indicate ZC sequence length, 0: Nzc, 1: Nrb*12 */
	timestampUTCSecondL uint32 /* Microseconds of GPS time maintained in UPC */
	timestampUTCSecondM uint32 /* Seconds of GPS time maintained in UPC */
}

type sensingDataIndS struct {
	sigNo  					uint16        /* Indicating for different control message */
	sfn						uint16            /* Range: 0~1023 */
	slotNo					uint16         /* Range: 0~19 */
	bbCellIndex				uint16    /* BBM level cell index, range for 3 cells is 0~2 */
	txNId					uint16          /* Represents for sending cell */
	rxNId					uint16          /* Represents for receiving cell */
	txBeamIndex				uint16    /* Range: 0~255, beamIndex for sensing tx cell */
	startSymbol				uint16    /* Supported value: 1 and 4, starting from 0 */
	pulseIndex				uint16     /* Range: 0 ~ pulseNum-1 */
	pulseSymIndex			uint16  /* Range: 0 ~ pulseSymNum-1 */
	antIndex				uint16       /* Range: 0 ~ antNum-1 */
	dataFormat				uint16     /* 1: 2x16; 2: 2x6+4; 3: 4x7+4 */
	reserved[2]				uint16    /* Reserved for 64bit align */
	dataExp					int16
	dataStreamSize			uint16
}

type EbcomidlHdrp Ebcom_idl_t

func formatStructHex(s interface{}) string {
	val := reflect.ValueOf(s)
	typ := reflect.TypeOf(s)
	if val.Kind() != reflect.Struct {
		return ""
	}

	result := typ.Name() + "{"
	for i := 0; i < val.NumField(); i++ {
		field := typ.Field(i)
		value := val.Field(i)
		result += field.Name + ": "

		switch value.Kind() {
		case reflect.Int, reflect.Int8, reflect.Int16, reflect.Int32, reflect.Int64:
			result += "0x" + strconv.FormatInt(value.Int(), 16)
		case reflect.Uint, reflect.Uint8, reflect.Uint16, reflect.Uint32, reflect.Uint64:
			result += "0x" + strconv.FormatUint(value.Uint(), 16)
		default:
			result += fmt.Sprintf("%+v", value)
		}

		if i < val.NumField()-1 {
			result += ", "
		}
	}
	result += "}"
	return result
}

func uint16ToLittleEndianBytes(val uint16) []byte {
	buf := make([]byte, 2)
	binary.LittleEndian.PutUint16(buf, val)
	// fmt.Println("buf:  \n",buf, val)
	return buf
}

func uint32ToLittleEndianBytes(val uint32) []byte {
	buf := make([]byte, 4)
	binary.LittleEndian.PutUint32(buf, val)
	return buf
}

func bigEndianBytesToUint16(data []byte) uint16 {
	// fmt.Println("binary.BigEndian.Uint16(data) : 	\n",binary.BigEndian.Uint16(data), data)
	return binary.BigEndian.Uint16(data)
}

func bigEndianBytesToUint32(data []byte) uint32 {
	// fmt.Println("binary.BigEndian.Uint32(data) : 	\n",binary.BigEndian.Uint32(data), data)
	return binary.BigEndian.Uint32(data)
}

func htonl_ebcomIdl(ebcomIdl_p *Ebcom_idl_t) {
	ebcomIdl_p.seqNo = bigEndianBytesToUint32(uint32ToLittleEndianBytes(ebcomIdl_p.seqNo))
}

func htonl_allocInd(allocInd_p *sensingAllocIndS) {
	allocInd_p.sigNo = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sigNo))
	//   fmt.Printf("htonl_allocInd: allocInd_p.sigNo: 0x%x \n",allocInd_p.sigNo)
	allocInd_p.sfn = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sfn))
	allocInd_p.slotNo = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.slotNo))
	allocInd_p.bbCellIndex = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.bbCellIndex))
	allocInd_p.cellCarrierFrequency = bigEndianBytesToUint32(uint32ToLittleEndianBytes(allocInd_p.cellCarrierFrequency))
	allocInd_p.scSpacing = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.scSpacing))
	allocInd_p.subcarrierNum = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.subcarrierNum))
	allocInd_p.pulseSymNum = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.pulseSymNum))
	allocInd_p.startSymbol = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.startSymbol))
	allocInd_p.txNId = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.txNId))
	allocInd_p.rxNId = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.rxNId))
	allocInd_p.pulseIndex = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.pulseIndex))
	allocInd_p.pulseNum = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.pulseNum))
	allocInd_p.pulseInterval = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.pulseInterval))
	allocInd_p.antNum = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.antNum))
	allocInd_p.isAntennaSpace = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.isAntennaSpace))
	allocInd_p.txBeamIndex = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.txBeamIndex))
	allocInd_p.minUlGainArpToBbCell32 = bigEndianBytesToUint32(uint32ToLittleEndianBytes(allocInd_p.minUlGainArpToBbCell32))
	allocInd_p.sensingScanInterval = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sensingScanInterval))
	allocInd_p.sensingSeqId = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sensingSeqId))
	allocInd_p.sensingBandWidth = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sensingBandWidth))
	allocInd_p.sensingZcLenFlag = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sensingZcLenFlag))
	allocInd_p.timestampUTCSecondL = bigEndianBytesToUint32(uint32ToLittleEndianBytes(allocInd_p.timestampUTCSecondL))
	allocInd_p.timestampUTCSecondM = bigEndianBytesToUint32(uint32ToLittleEndianBytes(allocInd_p.timestampUTCSecondM))
}

func htonl_dataInd(dataInd_p *sensingDataIndS) {
	dataInd_p.sigNo = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.sigNo))
	dataInd_p.sfn = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.sfn))
	dataInd_p.slotNo = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.slotNo))
	dataInd_p.bbCellIndex = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.bbCellIndex))
	dataInd_p.txNId = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.txNId))
	dataInd_p.rxNId = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.rxNId))
	dataInd_p.startSymbol = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.startSymbol))
	
	dataInd_p.pulseIndex = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.pulseIndex))
	dataInd_p.pulseSymIndex = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.pulseSymIndex))
	dataInd_p.antIndex = bigEndianBytesToUint16(uint16ToLittleEndianBytes(dataInd_p.antIndex))
}

// Read and count Ethernet frames
var frameCount uint64
var allocIndCount uint64
var customProtocolCount uint64
var nonMatchingPackets []string
var vlanPacketNums uint64
var diffLengthPackets uint64

func writeAllocInd(inputFile string, outputFile1 string, outputFile2 string) {
	// Open the pcapng file
	handle, err := os.Open(inputFile)
	if err != nil {
		log.Fatalf("Failed to open input file: %v", err)
	}
	defer handle.Close()

	// Initialize the pcapgo reader
	reader, err := pcapgo.NewNgReader(handle, pcapgo.DefaultNgReaderOptions)
	if err != nil {
		log.Fatal(err)
	}

	//0xabcd
	// allocInd, err := os.Create(outputFile1)
	// if err != nil {
	// 	log.Fatalf("Failed to create output pcapng file: %v", err)
	// }
	// writerAlloc, err := pcapgo.NewNgWriter(allocInd, reader.LinkType())
	// if err != nil {
	// 	log.Fatalf("Failed to create pcapng writer: %v", err)
	// }

	timestampFile, err := os.Create(outputFile2)
	if err != nil {
		log.Fatalf("Failed to create timestamp info file: %v", err)
	}
	// defer allocInd.Close()
	defer timestampFile.Close()

	// Setup progress bar
	bar := progressbar.Default(-1, "Parsing packets ......")
	// defer bar.Finish()
	alloc_index := 0
	// parts := strings.Split(outputFile2, "_")
	// portPart := parts[1]
	// re := regexp.MustCompile(`port(\d+)`)
	// match := re.FindStringSubmatch(portPart)
	// fmt.Fprintf(timestampFile, "Server: xe@10.163.233.30\n")
	// fmt.Fprintf(timestampFile, "Port: %s\n",match[1])
	//read packet
	for {
		data, ci, err := reader.ReadPacketData()
		if err == io.EOF {
			break
		} else if err != nil {
			// log.Fatal(err)
			log.Printf("Error reading packet: %v", err)
			continue
		}

		if ci.CaptureLength > ci.Length {
			diffLengthPackets++
			// log.Println("Capture length greater than actual length, skipping packet :%d", diffLengthPackets)
			ci.Length = ci.CaptureLength
		}
		ci.InterfaceIndex = 0
		packet := gopacket.NewPacket(data, reader.LinkType(), gopacket.Default)
		ethernetLayer := packet.Layer(layers.LayerTypeEthernet)
		if ethernetLayer != nil {
			frameCount++
			vlanLayer := packet.Layer(layers.LayerTypeDot1Q)
			etherFrame, _ := ethernetLayer.(*layers.Ethernet)
			if vlanLayer != nil {
				vlanPacketNums++
				vlan, _ := vlanLayer.(*layers.Dot1Q) //vlanLayer

				if uint64(vlan.Type) == 0xebc0 {
					Payload := etherFrame.Payload
					head := Payload[4:40]
					allocData := Payload[40:]

					var EbcomidlHdrp Ebcom_idl_t
					if len(head) < int(unsafe.Sizeof(EbcomidlHdrp)) {
						fmt.Println("EbcomidlHdrp Data slice is too small")
						return
					}
					EbcomidlHdrp = *(*Ebcom_idl_t)(unsafe.Pointer(&head[0]))
					// fmt.Println(formatStructHex(EbcomidlHdrp))
					htonl_ebcomIdl(&EbcomidlHdrp)
					//vlanID := vlan.VLANIdentifier
					// if vlanID == 1604 {
					// fmt.Fprintf(timestampFile, "valanId:%d  ci.Timestamp: [%v]", vlanID, ci.Timestamp)
					// fmt.Fprint(timestampFile, formatStructHex(EbcomidlHdrp))
					// fmt.Fprintf(timestampFile, "  ++++++")

					// }
					var allocInd sensingAllocIndS
					if len(allocData) < int(unsafe.Sizeof(allocInd)) {
						fmt.Println("allocInd Data slice is too small", len(allocData))
						fmt.Println("****payload ", Payload)
						fmt.Printf("****caplen:%d len:%d \n", ci.CaptureLength, ci.Length)
						return
					}
					allocInd = *(*sensingAllocIndS)(unsafe.Pointer(&allocData[0]))
					htonl_allocInd(&allocInd)
					// fmt.Fprintln(timestampFile, formatStructHex(allocInd))
					if EbcomidlHdrp.signo == 0 {
						if EbcomidlHdrp.nrOfSegs == 0 {
							// vlan, _ := vlanLayer.(*layers.Dot1Q) //vlanLayer
							// vlanID := vlan.VLANIdentifier
							// if vlanID == 1600 {
							// fmt.Fprintln(timestampFile, formatStructHex(allocInd))
							t0 := time.Unix(int64(allocInd.timestampUTCSecondM), 0)
							if allocInd.pulseIndex == 0 {
								if alloc_index == 0 {
									// fmt.Fprintf(timestampFile, "[AllocInd] sfn: %d Du_timestamp: [%s%06d] ci.Timestamp: [%v]  txBeamIndex :%d txNId :%d  rxNId :%d" +
									// 							"pulseIndex:%d timestampUTCSecondL:0x%x  timestampUTCSecondM: 0x%x, nrOfSegs: %d segIndex:%d vlanID: %d",
									// 							allocInd.sfn, t0.Format("2006-01-02 15:04:05."), allocInd.timestampUTCSecondL, ci.Timestamp,allocInd.txBeamIndex,allocInd.txNId, allocInd.rxNId,
									// 							allocInd.pulseIndex, allocInd.timestampUTCSecondL, allocInd.timestampUTCSecondM,EbcomidlHdrp.nrOfSegs, EbcomidlHdrp.segIndex, vlanID)
									fmt.Fprintf(timestampFile, "[AllocInd] sfn: %d Du_timestamp: [%s%06d] ci.Timestamp: [%v]",
																allocInd.sfn, t0.Format("2006-01-02 15:04:05."), allocInd.timestampUTCSecondL, ci.Timestamp)
									fmt.Fprintln(timestampFile)
									alloc_index++
								} else if alloc_index == 3 {
									alloc_index = 0
								} else {
									alloc_index++
								}
							}
						} else {
							// var dataInd sensingDataIndS
							// if len(allocData) < int(unsafe.Sizeof(dataInd)) {
							// 	fmt.Println("dataInd Data slice is too small", len(allocData))
							// 	fmt.Println("****payload ", Payload)
							// 	fmt.Printf("****caplen:%d len:%d \n", ci.CaptureLength, ci.Length)
							// 	return
							// }
							// dataInd = *(*sensingDataIndS)(unsafe.Pointer(&allocData[0]))
							// htonl_dataInd(&dataInd)
							// if dataInd.sigNo == 0xbcde {
							// 	if EbcomidlHdrp.segIndex == 1 {
							// 		fmt.Fprintf(timestampFile, "\t[DataInd] sfn: %d  pulseIndex:%d pulseSymIndex:%d txBeamIndex:%d antIndex:%d length:%d valanId:%d nrOfSegs: %d segIndex:%d ci.Timestamp: [%v]",
							// 									dataInd.sfn, dataInd.pulseIndex, dataInd.txBeamIndex, dataInd.pulseSymIndex, dataInd.antIndex, ci.Length, vlanID, EbcomidlHdrp.nrOfSegs, EbcomidlHdrp.segIndex, ci.Timestamp)
							// 		fmt.Fprintln(timestampFile)
							// 	}
							// } else if dataInd.sigNo == 0xccdd {
							// 	fmt.Fprintf(timestampFile, "\t[DataFillerInd] sfn: %d  pulseIndex:%d pulseSymIndex:%d txBeamIndex:%d antIndex:%d length:%d valanId:%d nrOfSegs: %d segIndex:%d ci.Timestamp: [%v]",
							// 									dataInd.sfn, dataInd.pulseIndex, dataInd.txBeamIndex, dataInd.pulseSymIndex, dataInd.antIndex, ci.Length, vlanID, EbcomidlHdrp.nrOfSegs, EbcomidlHdrp.segIndex, ci.Timestamp)
							// 	fmt.Fprintln(timestampFile)
							// }
							// fmt.Fprintf(timestampFile, "\t[DataInd] :nrOfSegs: %d length:%d segIndex:%d", EbcomidlHdrp.nrOfSegs, ci.Length, EbcomidlHdrp.segIndex)
							// fmt.Fprintln(timestampFile)
						}
					}
					if allocInd.sigNo == 0xabcd {
						allocIndCount++
						// fmt.Println("payload:", Payload)
						// t0 := time.Unix(int64(allocInd.timestampUTCSecondM), 0)
						// fmt.Fprintf(timestampFile, "[AllocInd] sfn: %d Du_timestamp: [%s%06d] ci.Timestamp: [%v]  txBeamIndex :%d txNId :%d  rxNId :%d" +
						// 							"  timestampUTCSecondL:0x%x  timestampUTCSecondM: 0x%x, nrOfSegs: %d segIndex:%d vlanID: %d ",
						// 							allocInd.sfn, t0.Format("2006-01-02 15:04:05."), allocInd.timestampUTCSecondL, ci.Timestamp,allocInd.txBeamIndex,allocInd.txNId, allocInd.rxNId,
						// 							allocInd., allocInd.timestampUTCSecondL, allocInd.timestampUTCSecondM,EbcomidlHdrp.nrOfSegs, EbcomidlHdrp.segIndex, vlanID)
						// _, err := fmt.Fprintf(timestampFile, "[AllocInd] sfn: %d ebcom_len: %d Du_timestamp: [%s%06d] seqNo: [0x%x]  "+
						// 	"slotNo: 0x%x \tframe ci.Timestamp: %d", allocInd.sfn, allocInd.sigNo, EbcomidlHdrp.ebcom_len, t0.Format("2006-01-02 15:04:05."),
						// 	allocInd.timestampUTCSecondL, EbcomidlHdrp.seqNo, allocInd.slotNo, ci.Timestamp.Nanosecond())
						// if err != nil {
						// 	fmt.Printf("Error writing to file: %v\n", err)
						// 	return
						// }
						// Write a newline
						// fmt.Println("nix Time (ci.Timestamp.UnixNano):", ci.Timestamp.Nanosecond())
						// fmt.Fprintf(timestampFile, "  Du_timestamp: [0x%x  %06d]  sfn: %d", allocInd.timestampUTCSecondM, allocInd.timestampUTCSecondL, allocInd.sfn)
						// fmt.Fprintln(timestampFile)
					} else if allocInd.sigNo == 0xccdd {
						// fmt.Printf("len: %d Data[", ci.Length);
						// for i := 0; i< ci.Length ; i++ {
						// 	fmt.Printf("%02x, ",data[i]);
						// }
						// fmt.Printf("]\n");
						// fmt.Fprintf(timestampFile, "\t[DataFillerInd] sfn: %d length:%d valanId:%d  nrOfSegs: %d segIndex:%d ci.Timestamp: [%v]\n",
						// 								allocInd.sfn, ci.Length, vlanID, EbcomidlHdrp.nrOfSegs, EbcomidlHdrp.segIndex, ci.Timestamp)
						// fmt.Fprintln(timestampFile)
					} else if allocInd.sigNo == 0xbcde {
						// fmt.Printf("len: %d Data[", ci.Length);
						// for i := 0; i< ci.Length ; i++ {
						// 	fmt.Printf("%02x, ",data[i]);
						// }
						// fmt.Printf("]\n");
						// if EbcomidlHdrp.segIndex == 1 {
						// 	fmt.Fprintf(timestampFile, "\t[DataInd] sfn: %d length:%d valanId:%d nrOfSegs: %d segIndex:%d ci.Timestamp: [%v]",
						// 								allocInd.sfn, ci.Length, vlanID, EbcomidlHdrp.nrOfSegs, EbcomidlHdrp.segIndex, ci.Timestamp)
						// 	fmt.Fprintln(timestampFile)
						// }
					}
				}
			}

			// err = writerAlloc.WritePacket(ci, data)
			// if err != nil {
			// 	log.Printf("Error writing packet to file: %v", err)
			// }

		}

		// Update progress bar
		bar.Add(1)
	}
	// Finish progress bar
	bar.Finish()
	// writerAlloc.Flush()
}

func WriteVlanPacket(protocolType uint64, outputDir string, inputFile string) {
	// Open the pcapng file
	handle, err := os.Open(inputFile)
	if err != nil {
		log.Fatalf("Failed to open input file: %v", err)
	}
	defer handle.Close()

	// Initialize the pcapgo reader
	reader, err := pcapgo.NewNgReader(handle, pcapgo.DefaultNgReaderOptions)
	if err != nil {
		log.Fatal(err)
	}

	files := make(map[uint16]*pcapgo.NgWriter)

	// Setup progress bar
	bar := progressbar.Default(-1, "Spliting packets by vlanId......")

	//read packet
	for {
		data, ci, err := reader.ReadPacketData()
		if err == io.EOF {
			break
		} else if err != nil {
			// log.Fatal(err)
			log.Printf("Error reading packet: %v", err)
			continue
		}

		if ci.CaptureLength > ci.Length {
			diffLengthPackets++
			// log.Println("Capture length greater than actual length, skipping packet :%d", diffLengthPackets)
			ci.Length = ci.CaptureLength
		}
		ci.InterfaceIndex = 0
		packet := gopacket.NewPacket(data, reader.LinkType(), gopacket.Default)
		vlanLayer := packet.Layer(layers.LayerTypeDot1Q)
		ethernetLayer := packet.Layer(layers.LayerTypeEthernet)
		if ethernetLayer != nil {
			frameCount++
			etherFrame, _ := ethernetLayer.(*layers.Ethernet)
			if vlanLayer != nil {
				vlanPacketNums++
				vlan, _ := vlanLayer.(*layers.Dot1Q) //vlanLayer
				vlanID := vlan.VLANIdentifier

				if uint64(vlan.Type) == protocolType {
					customProtocolCount++
				} else {
					srcMAC := etherFrame.SrcMAC
					dstMAC := etherFrame.DstMAC
					nonMatchingPackets = append(nonMatchingPackets, fmt.Sprintf("src MAC: %s, dst MAC: %s", srcMAC, dstMAC))
				}

				if _, exists := files[vlanID]; !exists {
					outputFilePath := filepath.Join(outputDir, fmt.Sprintf("vlan_%d.pcapng", vlanID))
					outputHandle, err := os.Create(outputFilePath)
					if err != nil {
						log.Fatalf("Failed to create output pcapng file: %v", err)
					}

					writer, err := pcapgo.NewNgWriter(outputHandle, reader.LinkType())
					if err != nil {
						log.Fatalf("Failed to create pcapng writer: %v", err)
					}
					files[vlanID] = writer
				}
				writer := files[vlanID]
				err = writer.WritePacket(ci, data)
				if err != nil {
					log.Printf("Error writing packet to file: %v", err)
				}
			}
		}
		bar.Add(1)
	}
	defer bar.Finish() 
	for _, writer := range files {
		writer.Flush()
	}

	log.Printf("Splitting complete. Check the output directory: %s\n", outputDir)
}

func main() {
	if len(os.Args) != 5 {
		log.Printf("Usage: %s <pcapng fil>\n", os.Args[0], len(os.Args), os.Args[4])
		return
	}

	pcapngFile := os.Args[1]
	outputDir := os.Args[2]
	protocolTypeHex := os.Args[3]

	protocolType, err := strconv.ParseUint(protocolTypeHex, 16, 64)
	if err != nil {
		log.Fatal(err)
	}
	log.Printf("protocolType: %d protocolTypeHex:%s\n", protocolType, protocolTypeHex)

	//Create output pcapng file dir
	if _, err := os.Stat(outputDir); os.IsNotExist(err) {
		err = os.Mkdir(outputDir, 0755)
		if err != nil {
			log.Fatalf("Failed to create output directory: %v", err)
		}
	}

	const outputFile1 = "./allocIndTimestamp.pcapng"
	// const outputFile2 = "./allocIndTimestamp.txt"
	outputFile2 := os.Args[4]
	writeAllocInd(pcapngFile, outputFile1, outputFile2)
	// WriteVlanPacket(protocolType, outputDir, pcapngFile)

	for _, pkt := range nonMatchingPackets {
		fmt.Println(pkt)
	}
	log.Printf("Total Number of Ethernet frames: %d allocIndCount:%d", frameCount, allocIndCount)
	log.Printf("Number of packets with protocol type 0x%x: %d  vlan packets: %d  CaptureLength > actual :%d", protocolType, customProtocolCount, vlanPacketNums, diffLengthPackets)

}
