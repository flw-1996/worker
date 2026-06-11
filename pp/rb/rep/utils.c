#include <arpa/inet.h>
#include "utils.h"


void *
our_safe_malloc(size_t len, const char *funcname, int line, const char *file)
{
    u_char *ptr;

    if ((ptr = malloc(len)) == NULL) {
        fprintf(stderr, "ERROR in %s:%s() line %d: Unable to malloc() %zu bytes/n", file, funcname, line, len);
        exit(-1);
    }

    /* zero memory */
    memset(ptr, 0, len);

    /* wrapped inside an #ifdef for better performance */
    // dbgx(5, "Malloc'd %zu bytes in %s:%s() line %d", len, file, funcname, line);

    return (void *)ptr;
}

void ntohl_allocInd(sensingAllocIndS* allocInd_p)
{
    allocInd_p->sigNo                  = be16toh(allocInd_p->sigNo);
    allocInd_p->sfn                    = be16toh(allocInd_p->sfn);
    allocInd_p->slotNo                 = be16toh(allocInd_p->slotNo);
    allocInd_p->bbCellIndex            = be16toh(allocInd_p->bbCellIndex);
    allocInd_p->cellCarrierFrequency   = ntohl(allocInd_p->cellCarrierFrequency);
    allocInd_p->scSpacing              = be16toh(allocInd_p->scSpacing);
    allocInd_p->subcarrierNum          = be16toh(allocInd_p->subcarrierNum);
    allocInd_p->pulseSymNum            = be16toh(allocInd_p->pulseSymNum);
    allocInd_p->startSymbol            = be16toh(allocInd_p->startSymbol);
    allocInd_p->txNId                  = be16toh(allocInd_p->txNId);
    allocInd_p->rxNId                  = be16toh(allocInd_p->rxNId);
    allocInd_p->pulseIndex             = be16toh(allocInd_p->pulseIndex);
    allocInd_p->pulseNum               = be16toh(allocInd_p->pulseNum);
    allocInd_p->pulseInterval          = be16toh(allocInd_p->pulseInterval);
    allocInd_p->antNum                 = be16toh(allocInd_p->antNum);
    allocInd_p->isAntennaSpace         = be16toh(allocInd_p->isAntennaSpace);
    allocInd_p->txBeamIndex            = be16toh(allocInd_p->txBeamIndex);
    allocInd_p->minUlGainArpToBbCell32 = ntohl(allocInd_p->minUlGainArpToBbCell32);
    allocInd_p->sensingScanInterval    = be16toh(allocInd_p->sensingScanInterval);
    allocInd_p->sensingSeqId           = be16toh(allocInd_p->sensingSeqId);
    allocInd_p->sensingBandWidth       = be16toh(allocInd_p->sensingBandWidth);
    allocInd_p->sensingCandidateIdLen  = be16toh(allocInd_p->sensingCandidateIdLen);
    allocInd_p->timestampUTCSecondL    = ntohl(allocInd_p->timestampUTCSecondL);
    allocInd_p->timestampUTCSecondM    = ntohl(allocInd_p->timestampUTCSecondM);
}

void htonl_allocInd(sensingAllocIndS* allocInd_p)
{
    allocInd_p->sigNo                  = htobe16(allocInd_p->sigNo);
    allocInd_p->sfn                    = htobe16(allocInd_p->sfn);
    allocInd_p->slotNo                 = htobe16(allocInd_p->slotNo);
    allocInd_p->bbCellIndex            = htobe16(allocInd_p->bbCellIndex);
    allocInd_p->cellCarrierFrequency   = htonl(allocInd_p->cellCarrierFrequency);
    allocInd_p->scSpacing              = htobe16(allocInd_p->scSpacing);
    allocInd_p->subcarrierNum          = htobe16(allocInd_p->subcarrierNum);
    allocInd_p->pulseSymNum            = htobe16(allocInd_p->pulseSymNum);
    allocInd_p->startSymbol            = htobe16(allocInd_p->startSymbol);
    allocInd_p->txNId                  = htobe16(allocInd_p->txNId);
    allocInd_p->rxNId                  = htobe16(allocInd_p->rxNId);
    allocInd_p->pulseIndex             = htobe16(allocInd_p->pulseIndex);
    allocInd_p->pulseNum               = htobe16(allocInd_p->pulseNum);
    allocInd_p->pulseInterval          = htobe16(allocInd_p->pulseInterval);
    allocInd_p->antNum                 = htobe16(allocInd_p->antNum);
    allocInd_p->isAntennaSpace         = htobe16(allocInd_p->isAntennaSpace);
    allocInd_p->txBeamIndex            = htobe16(allocInd_p->txBeamIndex);
    allocInd_p->minUlGainArpToBbCell32 = htonl(allocInd_p->minUlGainArpToBbCell32);
    allocInd_p->sensingScanInterval    = htobe16(allocInd_p->sensingScanInterval);
    allocInd_p->sensingSeqId           = htobe16(allocInd_p->sensingSeqId);
    allocInd_p->sensingBandWidth       = htobe16(allocInd_p->sensingBandWidth);
    allocInd_p->sensingCandidateIdLen  = htobe16(allocInd_p->sensingCandidateIdLen);
    allocInd_p->timestampUTCSecondL    = htonl(allocInd_p->timestampUTCSecondL);
    allocInd_p->timestampUTCSecondM    = htonl(allocInd_p->timestampUTCSecondM);
}

void ntohl_dataInd(sensingDataIndS* dataInd_p)
{
    dataInd_p->sfn            = be16toh(dataInd_p->sfn);
    dataInd_p->slotNo         = be16toh(dataInd_p->slotNo);
    dataInd_p->bbCellIndex    = be16toh(dataInd_p->bbCellIndex);
    dataInd_p->txNId          = be16toh(dataInd_p->txNId);
    dataInd_p->rxNId          = be16toh(dataInd_p->rxNId);
    dataInd_p->txBeamIndex    = be16toh(dataInd_p->txBeamIndex);
    dataInd_p->startSymbol    = be16toh(dataInd_p->startSymbol);
    dataInd_p->pulseIndex     = be16toh(dataInd_p->pulseIndex);
    dataInd_p->pulseSymIndex  = be16toh(dataInd_p->pulseSymIndex);
    dataInd_p->antIndex       = be16toh(dataInd_p->antIndex);
    dataInd_p->dataExp        = be16toh(dataInd_p->dataExp);
    dataInd_p->dataStreamSize = be16toh(dataInd_p->dataStreamSize);
}

void htonl_dataInd(sensingDataIndS* dataInd_p)
{
    dataInd_p->sfn            = htobe16(dataInd_p->sfn);
    dataInd_p->slotNo         = htobe16(dataInd_p->slotNo);
    dataInd_p->bbCellIndex    = htobe16(dataInd_p->bbCellIndex);
    dataInd_p->txNId          = htobe16(dataInd_p->txNId);
    dataInd_p->rxNId          = htobe16(dataInd_p->rxNId);
    dataInd_p->txBeamIndex    = htobe16(dataInd_p->txBeamIndex);
    dataInd_p->startSymbol    = htobe16(dataInd_p->startSymbol);
    dataInd_p->pulseIndex     = htobe16(dataInd_p->pulseIndex);
    dataInd_p->pulseSymIndex  = htobe16(dataInd_p->pulseSymIndex);
    dataInd_p->antIndex       = htobe16(dataInd_p->antIndex);
    dataInd_p->dataExp        = htobe16(dataInd_p->dataExp);
    dataInd_p->dataStreamSize = htobe16(dataInd_p->dataStreamSize);
}
