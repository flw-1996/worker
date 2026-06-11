package main

import (
	"container/heap"
	"encoding/binary"
	"fmt"
	"io"
	"log"
	"os"
	"reflect"
	"strconv"
	"time"
	"unsafe"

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
	sensingCandidateIdLen uint16
	/* Indicate ZC sequence length, 0: Nzc, 1: Nrb*12 */
	timestampUTCSecondL uint32 /* Microseconds of GPS time maintained in UPC */
	timestampUTCSecondM uint32 /* Seconds of GPS time maintained in UPC */
}

func uint16ToLittleEndianBytes(val uint16) []byte {
	buf := make([]byte, 2)
	binary.LittleEndian.PutUint16(buf, val)
	return buf
}

func uint32ToLittleEndianBytes(val uint32) []byte {
	buf := make([]byte, 4)
	binary.LittleEndian.PutUint32(buf, val)
	return buf
}

func bigEndianBytesToUint16(data []byte) uint16 {
	return binary.BigEndian.Uint16(data)
}

func bigEndianBytesToUint32(data []byte) uint32 {
	return binary.BigEndian.Uint32(data)
}

func htonl_ebcomIdl(ebcomIdl_p *Ebcom_idl_t) {
	ebcomIdl_p.seqNo = bigEndianBytesToUint32(uint32ToLittleEndianBytes(ebcomIdl_p.seqNo))
}

func htonl_allocInd(allocInd_p *sensingAllocIndS) {
	allocInd_p.sigNo = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sigNo))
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
	allocInd_p.sensingCandidateIdLen = bigEndianBytesToUint16(uint16ToLittleEndianBytes(allocInd_p.sensingCandidateIdLen))
	allocInd_p.timestampUTCSecondL = bigEndianBytesToUint32(uint32ToLittleEndianBytes(allocInd_p.timestampUTCSecondL))
	allocInd_p.timestampUTCSecondM = bigEndianBytesToUint32(uint32ToLittleEndianBytes(allocInd_p.timestampUTCSecondM))
}

type EbcomidlHdrp Ebcom_idl_t

// PacketWithTimestamp
type PacketWithTimestamp struct {
	Timestamp      time.Time
	Data           []byte
	CI             gopacket.CaptureInfo
	FileIndex      int
	TimestampUTCMs uint32 //ms
	TimestampUTCS  uint32 //s
	IsAllocIndData bool
	SeqNo          uint32
}

type PacketHeap []PacketWithTimestamp

var FrameCount uint64
var EbcomCount uint64
var NonEbcomCount uint64
var AllocIndCount uint64

func (h PacketHeap) Len() int { return len(h) }
func (h PacketHeap) Less(i, j int) bool {
	if h[i].Timestamp == h[j].Timestamp {
		if h[i].IsAllocIndData && h[j].IsAllocIndData {
			if h[i].TimestampUTCS == h[j].TimestampUTCS && h[i].TimestampUTCMs == h[j].TimestampUTCMs {
				fmt.Println("\t*** both AllocIndData")
				return h[i].SeqNo < h[j].SeqNo
			}
		}
		return h[i].SeqNo < h[j].SeqNo
	}
	if h[i].IsAllocIndData && h[j].IsAllocIndData {
		if h[i].TimestampUTCS != h[j].TimestampUTCS {
			return h[i].TimestampUTCS < h[j].TimestampUTCS
		}
		return h[i].TimestampUTCMs < h[j].TimestampUTCMs
	}
	// If only one has MSandS
	// if h[i].IsAllocIndData {
	// 	// t := time.Unix(int64(h[i].TimestampUTCS), 0)
	// 	// fmt.Printf("\t*** Timestamps:%v  ***Du_timestamp: [%s%06d]", h[i].Timestamp, t.Format("2006-01-02 15:04:05."), h[i].TimestampUTCMs)
	// 	return h[i].SeqNo < h[j].SeqNo
	// }
	// if h[j].IsAllocIndData {
	// 	return h[i].SeqNo < h[j].SeqNo
	// }
	// Otherwise, compare by Timestamp
	return h[i].Timestamp.Before(h[j].Timestamp)
}

func (h PacketHeap) Swap(i, j int) { h[i], h[j] = h[j], h[i] }

func (h *PacketHeap) Push(x interface{}) {
	packet := x.(PacketWithTimestamp)
	*h = append(*h, packet)
}

func (h *PacketHeap) Pop() interface{} {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[0 : n-1]
	return x
}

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

func pretty_print_packet(timestampFile io.Writer, data []byte, ci gopacket.CaptureInfo, linkType layers.LinkType) (uint32, uint32, uint32, bool, bool) {
	FrameCount++
	packet := gopacket.NewPacket(data, linkType, gopacket.Default)
	ethernetLayer := packet.Layer(layers.LayerTypeEthernet)
	if ethernetLayer != nil {
		vlanLayer := packet.Layer(layers.LayerTypeDot1Q)
		etherFrame, _ := ethernetLayer.(*layers.Ethernet)
		if vlanLayer != nil {
			vlan, _ := vlanLayer.(*layers.Dot1Q) //vlanLayer
			if uint64(vlan.Type) == 0xebc0 {
				EbcomCount++
				Payload := etherFrame.Payload
				head := Payload[4:40]
				allocData := Payload[40:]

				var EbcomidlHdrp Ebcom_idl_t
				if len(head) < int(unsafe.Sizeof(EbcomidlHdrp)) {
					fmt.Println("EbcomidlHdrp Data slice is too small")
					return 0, 0, 0, false, false
				}
				EbcomidlHdrp = *(*Ebcom_idl_t)(unsafe.Pointer(&head[0]))
				htonl_ebcomIdl(&EbcomidlHdrp)

				var allocInd sensingAllocIndS
				if len(allocData) < int(unsafe.Sizeof(allocInd)) {
					fmt.Println("allocInd Data slice is too small", len(allocData))
					return 0, 0, 0, false, false
				}
				allocInd = *(*sensingAllocIndS)(unsafe.Pointer(&allocData[0]))
				htonl_allocInd(&allocInd)
				if allocInd.sigNo == 0xabcd {
					AllocIndCount++
					// fmt.Fprintf(timestampFile, "Timestamps:%v  Next Timestamps: %v  t0:%s ------ t1:%s  ***Du_timestamp: [%s%06d]\n",
					// 	packet.CI.Timestamp, nextCI.Timestamp.UTC(), t0.Format("2006-01-02 15:04:05.000000000 MST"),
					// 	t1.Format("2006-01-02 15:04:05.000000000 MST"), t2.Format("2006-01-02 15:04:05."), allocInd.timestampUTCSecondL)
					// fmt.Fprintf(timestampFile, "Timestamps:%v  ***Du_timestamp: [%s%06d] Mt:second:0x%x ms:0x%x\n",
					// 	ci.Timestamp, t2.Format("2006-01-02 15:04:05."), allocInd.timestampUTCSecondL, allocInd.timestampUTCSecondM, allocInd.timestampUTCSecondL)
					return EbcomidlHdrp.seqNo, allocInd.timestampUTCSecondM, allocInd.timestampUTCSecondL, true, true
				}
				return EbcomidlHdrp.seqNo, 0, 0, true, false
			}
		}
	}
	NonEbcomCount++
	return 0, 0, 0, false, false
}

func main() {
	if len(os.Args) != 5 {
		fmt.Printf("Usage: %s input1.pcapng input2.pcapng input3.pcapng output.pcapng\n", os.Args[0])
		return
	}

	inputFiles := os.Args[1:4]
	outputFile := os.Args[4]
	for i, arg := range os.Args {
		fmt.Printf("Argument %d: %s\n", i, arg)
	}

	// open and read all packet
	var readers []*pcapgo.NgReader
	packetHeap := &PacketHeap{}
	heap.Init(packetHeap)

	for _, file := range inputFiles {
		handle, err := os.Open(file)
		if err != nil {
			log.Fatalf("Failed to open file %s: %v\n", file, err)
		}
		defer handle.Close()

		reader, err := pcapgo.NewNgReader(handle, pcapgo.DefaultNgReaderOptions)
		if err != nil {
			log.Fatalf("Failed to create pcapng reader for file %s: %v\n", file, err)
		}
		readers = append(readers, reader)
	}

	// write to output file
	outputHandle, err := os.Create(outputFile)
	if err != nil {
		log.Fatalf("Failed to create output file %s: %v\n", outputFile, err)
	}
	defer outputHandle.Close()

	timestampFile, err := os.Create("./example.txt")
	defer timestampFile.Close()

	writer, err := pcapgo.NewNgWriter(outputHandle, readers[0].LinkType())
	if err != nil {
		log.Fatalf("Failed to create pcapng writer: %v\n", err)
	}
	defer writer.Flush()
	fmt.Printf("Merging packets to %s\n", outputFile)

	bar := progressbar.Default(-1, "Merging packets")

	for i, reader := range readers {
		for {
			data, ci, err := reader.ReadPacketData()
			if err == nil {
				if ci.CaptureLength > ci.Length {
					ci.Length = ci.CaptureLength
				}
				ci.InterfaceIndex = 0
				seqNo, sec, msec, isEbcom, isAlloc := pretty_print_packet(timestampFile, data, ci, reader.LinkType())
				packet := PacketWithTimestamp{Timestamp: ci.Timestamp, Data: data, CI: ci, FileIndex: i,
					TimestampUTCMs: msec, TimestampUTCS: sec, IsAllocIndData: isAlloc, SeqNo: seqNo}
				if isEbcom {
					fmt.Printf("Ci.timestamp: %v\n", ci.Timestamp)
					heap.Push(packetHeap, packet)
					break
				}
			} else if err == io.EOF {
				fmt.Println("reached end of file:", err)
				break
			} else {
				log.Fatalf("Failed to read Packet Data: %v", err)
				break
			}
		}

	}

	fmt.Printf("Debug packetHeap.Len()%d\n", packetHeap.Len())
	var writePackCount uint32
	for packetHeap.Len() > 0 {
		packet := heap.Pop(packetHeap).(PacketWithTimestamp)
		if err := writer.WritePacket(packet.CI, packet.Data); err != nil {
			log.Fatalf("Failed to write packet: %v", err)
		}
		writePackCount++

		for {
			nextData, nextCI, err := readers[packet.FileIndex].ReadPacketData()
			if err == nil {
				if nextCI.CaptureLength > nextCI.Length {
					nextCI.Length = nextCI.CaptureLength
				}
				nextCI.InterfaceIndex = 0
				seqNo, sec, msec, isEbcom, isAlloc := pretty_print_packet(timestampFile, nextData, nextCI, readers[packet.FileIndex].LinkType())
				nextPacket := PacketWithTimestamp{Timestamp: nextCI.Timestamp, Data: nextData, CI: nextCI, FileIndex: packet.FileIndex,
					TimestampUTCMs: msec, TimestampUTCS: sec, IsAllocIndData: isAlloc, SeqNo: seqNo}
				if isEbcom {
					heap.Push(packetHeap, nextPacket)
					break
				}
			} else if err == io.EOF {
				fmt.Println("reached end of file:", err)
				break
			} else {
				log.Fatalf("Failed to read Packet Data: %v", err)
				break
			}
		}
		bar.Add(1)
	}
	bar.Finish()
	fmt.Printf("Total Number of Ethernet_frames: %d EBCOM_frame:%d NonEbcomCount:%d  AllocInd_frames:%d writePackCount:%d\n",
		FrameCount, EbcomCount, NonEbcomCount, AllocIndCount, writePackCount)
	fmt.Println("Merge completed successfully!")
}
