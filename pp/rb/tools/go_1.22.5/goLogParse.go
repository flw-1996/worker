package main

import (
	"unsafe"
	"encoding/binary"
	"reflect"
	"fmt"
	"io"
	"log"
	"os"
	"path/filepath"
	"strconv"
	"time"

	"github.com/schollz/progressbar/v3"
	"github.com/google/gopacket"
	"github.com/google/gopacket/layers"
	"github.com/google/gopacket/pcapgo"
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
	segIndex          uint8  /* seg index */
	padding           uint8 /* padding */
}
type sensingAllocIndS struct
{
  sigNo uint16          /* Indicating for different control message */
  sfn uint16            /* Range: 0~1023 */
  slotNo uint16         /* Range: 0~19 */
  bbCellIndex uint16    /* BBM level cell index, range for 3 cells is 0~2 */
  cellCarrierFrequency uint32
                      /* Carrier frequency of the cell, unit:kHz */
  scSpacing uint16      /* Sub carrier spacing, unit:kHz */
  subcarrierNum uint16  /* Sub carrier number */
  pulseSymNum uint16    /* Default: 2 */
  startSymbol uint16    /* Supported value: 1 and 4, starting from 0 */
  txNId uint16          /* Represents for sending cell */
  rxNId uint16          /* Represents for receiving cell */
  pulseIndex uint16     /* Range: 0 ~ pulseNum-1 */
  pulseNum uint16       /* Default: 64, range: 0~1000 */
  pulseInterval uint16  /* Default: 5, Unit: 0.5ms */
  antNum uint16         /* Default:64 */
  isAntennaSpace uint16 /* Antenna space or SDFT beam space */
  txBeamIndex uint16    /* Range: 0~255, beamIndex for sensing tx cell */
  minUlGainArpToBbCell32 uint32
                      /* Used to calculate dBm power in X86 */
  sensingScanInterval uint16
                      /* Possible values: 16, 32, 48, 64, 80, 96 */
  sensingSeqId uint16   /* Sensing SeqId for MF */
  sensingBandWidth uint16
                      /* Bandwidth of sensing signal
                       * 0: full 273 PRB;
                       * 1: first 136 PRB of full bandwidth;
                       * 2: second 136 PRB of full bandwidth */
  sensingZcLenFlag uint16
                      /* Indicate ZC sequence length, 0: Nzc, 1: Nrb*12 */
  timestampUTCSecondL uint32  /* Microseconds of GPS time maintained in UPC */
  timestampUTCSecondM uint32  /* Seconds of GPS time maintained in UPC */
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

func uint16ToBigEndianBytes(val uint16) []byte {
    buf := make([]byte, 2)
    binary.LittleEndian.PutUint16(buf, val)
	// fmt.Println("buf:  \n",buf, val) 
    return buf
}

func uint32ToBigEndianBytes(val uint32) []byte {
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

func htonl_allocInd(allocInd_p *sensingAllocIndS) {
  allocInd_p.sigNo                  = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.sigNo))
//   fmt.Printf("htonl_allocInd: allocInd_p.sigNo: 0x%x \n",allocInd_p.sigNo) 
  allocInd_p.sfn                    = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.sfn))
  allocInd_p.slotNo                 = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.slotNo))
  allocInd_p.bbCellIndex            = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.bbCellIndex))
  allocInd_p.cellCarrierFrequency   = bigEndianBytesToUint32(uint32ToBigEndianBytes(allocInd_p.cellCarrierFrequency))
  allocInd_p.scSpacing              = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.scSpacing))
  allocInd_p.subcarrierNum          = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.subcarrierNum))
  allocInd_p.pulseSymNum            = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.pulseSymNum))
  allocInd_p.startSymbol            = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.startSymbol))
  allocInd_p.txNId                  = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.txNId))
  allocInd_p.rxNId                  = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.rxNId))
  allocInd_p.pulseIndex             = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.pulseIndex))
  allocInd_p.pulseNum               = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.pulseNum))
  allocInd_p.pulseInterval          = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.pulseInterval))
  allocInd_p.antNum                 = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.antNum))
  allocInd_p.isAntennaSpace         = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.isAntennaSpace))
  allocInd_p.txBeamIndex            = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.txBeamIndex))
  allocInd_p.minUlGainArpToBbCell32 = bigEndianBytesToUint32(uint32ToBigEndianBytes(allocInd_p.minUlGainArpToBbCell32))
  allocInd_p.sensingScanInterval    = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.sensingScanInterval))
  allocInd_p.sensingSeqId           = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.sensingSeqId))
  allocInd_p.sensingBandWidth       = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.sensingBandWidth))
  allocInd_p.sensingZcLenFlag       = bigEndianBytesToUint16(uint16ToBigEndianBytes(allocInd_p.sensingZcLenFlag))
  allocInd_p.timestampUTCSecondL    = bigEndianBytesToUint32(uint32ToBigEndianBytes(allocInd_p.timestampUTCSecondL))
  allocInd_p.timestampUTCSecondM    = bigEndianBytesToUint32(uint32ToBigEndianBytes(allocInd_p.timestampUTCSecondM))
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
	allocInd, err := os.Create(outputFile1)
	if err != nil {
		log.Fatalf("Failed to create output pcapng file: %v", err)
	}
	writerAlloc, err := pcapgo.NewNgWriter(allocInd, reader.LinkType())
	if err != nil {
		log.Fatalf("Failed to create pcapng writer: %v", err)
	}

	timestampFile, err := os.Create(outputFile2)
	if err != nil {
		log.Fatalf("Failed to create timestamp info file: %v", err)
	}
	// defer allocInd.Close()
	defer timestampFile.Close()

	// Setup progress bar
	bar := progressbar.Default(-1, "Parsing packets ......")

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
			// vlanLayer := packet.Layer(layers.LayerTypeDot1Q)
			etherFrame, _ := ethernetLayer.(*layers.Ethernet)

			Payload := etherFrame.Payload
			head := Payload[4:40]
			allocData := Payload[40:]

			var EbcomidlHdrp Ebcom_idl_t
			if len(head) < int(unsafe.Sizeof(EbcomidlHdrp)) {
				fmt.Println("Data slice is too small")
				return
			}
			EbcomidlHdrp = *(*Ebcom_idl_t)(unsafe.Pointer(&head[0]))
			// fmt.Println(formatStructHex(EbcomidlHdrp))

			var allocInd sensingAllocIndS
			if len(allocData) < int(unsafe.Sizeof(allocInd)) {
				fmt.Println("Data slice is too small")
				return
			}
			allocInd = *(*sensingAllocIndS)(unsafe.Pointer(&allocData[0]))
			htonl_allocInd(&allocInd)

			if allocInd.sigNo == 0xabcd{
				allocIndCount++
				t0 := time.Unix(int64(allocInd.timestampUTCSecondM), 0)
				_, err :=fmt.Fprintf(timestampFile, "sigNo: [0x%x] ebcom_len: %d Du_timestamp: [%s%06d] seqNo: [0x%x] sfn: 0x%x "+
									"slotNo: 0x%x \tframe ci.Timestamp: %s", allocInd.sigNo, EbcomidlHdrp.ebcom_len, t0.Format("2006-01-02 15:04:05."), 
									allocInd.timestampUTCSecondL, EbcomidlHdrp.seqNo, allocInd.sfn, allocInd.slotNo, ci.Timestamp.Format("2006-01-02 15:04:05"))
				if err != nil {
					fmt.Printf("Error writing to file: %v\n", err)
					return
				}
				// Write a newline
				fmt.Fprintln(timestampFile)
			}
			err = writerAlloc.WritePacket(ci, data)
			if err != nil {
				log.Printf("Error writing packet to file: %v", err)
			}
			
		}
		
		// Update progress bar
		bar.Add(1)
	}
	// Finish progress bar
	bar.Finish()
	writerAlloc.Flush()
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
	bar.Finish()
	for _, writer := range files {
		writer.Flush()
	}

	fmt.Printf("Splitting complete. Check the output directory: %s\n", outputDir)
}

func main() {
	if len(os.Args) != 4 {
		fmt.Printf("Usage: %s <pcapng fil>\n", os.Args[0])
		return
	}

	pcapngFile := os.Args[1]
	outputDir := os.Args[2]
	protocolTypeHex := os.Args[3]

	protocolType, err := strconv.ParseUint(protocolTypeHex, 16, 64)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("protocolType: %d protocolTypeHex:%s\n", protocolType, protocolTypeHex)

	//Create output pcapng file dir
	if _, err := os.Stat(outputDir); os.IsNotExist(err) {
		err = os.Mkdir(outputDir, 0755)
		if err != nil {
			log.Fatalf("Failed to create output directory: %v", err)
		}
	}

	const outputFile1 = "./allocIndTimestamp.pcapng"
	const outputFile2 = "./allocIndTimestamp.txt"
	writeAllocInd(pcapngFile, outputFile1, outputFile2)

	for _, pkt := range nonMatchingPackets {
		fmt.Println(pkt)
	}
	fmt.Printf("Total Number of Ethernet frames: %d allocIndCount:%d\n", frameCount,allocIndCount)
	fmt.Printf("Number of packets with protocol type 0x%x: %d  vlan packets: %d  CaptureLength > actual :%d\n", protocolType, customProtocolCount, vlanPacketNums, diffLengthPackets)

}
