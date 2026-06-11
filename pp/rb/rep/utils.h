#pragma once

#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <zmq.h>

#define NUM_PULSE_PER_SNAPSHOT      64
#define NUM_VLAN                    4
#define NUM_ALLOCIND_PER_PULSE      1
#define NUM_DATACIND_PER_PULSE_SEG  128
#define NUM_SEGMENT_PER_DATACIND    3
#define NUM_EXTRA_PKT               1000
#define SNAPSHOT_SIZE   (NUM_PULSE_PER_SNAPSHOT * NUM_VLAN * \
                         (NUM_ALLOCIND_PER_PULSE + NUM_DATACIND_PER_PULSE_SEG * NUM_SEGMENT_PER_DATACIND) + NUM_EXTRA_PKT)

#define PACKET_HEADROOM 512 /* additional headroom allocated for packets to accommodate editing */

typedef uint8_t     U8;
typedef uint16_t   U16;
typedef int16_t    S16;
typedef uint32_t   U32;
typedef int32_t    S32;

typedef struct ebcom_idl_t
{
    U8 rpt;                /* Revision + Prim Type */
    U8 svc;                /* Service Control */
    U16 ebcom_len;         /* EBCom Header + Payload */
    U8 seq;                /* Sequence */
    U8 res[7];             /* Reserved */
    U8 ctrl;               /* Control */
    U32 xcep_n_qid : 24;   /* TID (Tor ID) and QID (Queue ID) */
    U8 r;                  /* Reserved */
    U8 trace;              /* Token Trace Mask */
    U16 signo;             /* Tnythrd Modes */

    U32 extraData;         /* extra application data */
    U32 seqNo;             /* IDL2 data sending sequence # from 0 to 0x7fffffffUL */
    U16 msgNo;             /* inter-ME msgNum */
    U16 bufferSizeInWords; /* payload buffer size in words(2 bytes) */
    U16 sessionId : 8;     /* index to IDL rxSession and re-assembly buffer */
    U16 nrOfSegs : 8;      /* number of segmentations, 0 means no segmentation*/
    U16 segIndex : 8;      /* seg index */
    U16 srcDuId : 2;       /* source DU ID */
    U16 srcSnid : 2;       /* LPP_getSnid() */
    U16 prio : 2;          /* signal priority when it is sent from IDL2 to app */
    U16 padding : 2;       /* padding */
    U8 payload[];          /* Payload */
} ebcom_idl_t;

/* One allocInd per resource per slot */
typedef struct sensingAllocIndS
{
    U16 sigNo;          /* Indicating for different control message */
    U16 sfn;            /* Range: 0~1023 */
    U16 slotNo;         /* Range: 0~19 */
    U16 bbCellIndex;    /* BBM level cell index, range for 3 cells is 0~2 */
    U32 cellCarrierFrequency;
                        /* Carrier frequency of the cell, unit:kHz */
    U16 scSpacing;      /* Sub carrier spacing, unit:kHz */
    U16 subcarrierNum;  /* Sub carrier number */
    U16 pulseSymNum;    /* Default: 2 */
    U16 startSymbol;    /* Supported value: 1 and 4, starting from 0 */
    U16 txNId;          /* Represents for sending cell */
    U16 rxNId;          /* Represents for receiving cell */
    U16 pulseIndex;     /* Range: 0 ~ pulseNum-1 */
    U16 pulseNum;       /* Default: 64, range: 0~1000 */
    U16 pulseInterval;  /* Default: 5, Unit: 0.5ms */
    U16 antNum;         /* Default:64 */
    U16 isAntennaSpace; /* Antenna space or SDFT beam space */
    U16 txBeamIndex;    /* Range: 0~255, beamIndex for sensing tx cell */
    S32 minUlGainArpToBbCell32;
                        /* Used to calculate dBm power in X86 */
    U16 sensingScanInterval;
                        /* Possible values: 16, 32, 48, 64, 80, 96 */
    S16 sensingSeqId;   /* Sensing SeqId for MF */
    U16 sensingBandWidth;
                        /* Bandwidth of sensing signal
                        * 0: full 273 PRB;
                        * 1: first 136 PRB of full bandwidth;
                        * 2: second 136 PRB of full bandwidth */
    U16 sensingCandidateIdLen;
    U32 timestampUTCSecondL;  /* Microseconds of GPS time maintained in UPC */
    U32 timestampUTCSecondM;  /* Seconds of GPS time maintained in UPC */
} sensingAllocIndS;

/* Per ant data is sent to X86 */
typedef struct sensingDataIndS
{
    U16 sigNo;          /* Indicating for different control message */
    U16 sfn;            /* Range: 0~1023 */
    U16 slotNo;         /* Range: 0~19 */
    U16 bbCellIndex;    /* BBM level cell index, range for 3 cells is 0~2 */
    U16 txNId;          /* Represents for sending cell */
    U16 rxNId;          /* Represents for receiving cell */
    U16 txBeamIndex;    /* Range: 0~255, beamIndex for sensing tx cell */
    U16 startSymbol;    /* Supported value: 1 and 4, starting from 0 */
    U16 pulseIndex;     /* Range: 0 ~ pulseNum-1 */
    U16 pulseSymIndex;  /* Range: 0 ~ pulseSymNum-1 */
    U16 antIndex;       /* Range: 0 ~ antNum-1 */
    U16 reserved[3];    /* Reserved for 64bit align */
    S16 dataExp;
    U16 dataStreamSize;
    U16 payload[];
} sensingDataIndS;


/* our "safe" implimentations of functions which allocate memory */
#define safe_malloc(x) our_safe_malloc(x, __FUNCTION__, __LINE__, __FILE__)

void *our_safe_malloc(size_t len, const char *, int, const char *);
void htonl_dataInd(sensingDataIndS* dataInd_p);
void ntohl_dataInd(sensingDataIndS* dataInd_p);
void htonl_allocInd(sensingAllocIndS* allocInd_p);
void ntohl_allocInd(sensingAllocIndS* allocInd_p);