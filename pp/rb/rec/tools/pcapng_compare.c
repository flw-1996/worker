#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <arpa/inet.h>
#include <net/ethernet.h>

#define PCAPNG_BLOCK_TYPE_SHB  0x0A0D0D0A  // Section Header Block
#define PCAPNG_BLOCK_TYPE_IDB  0x00000001  // Interface Description Block
#define PCAPNG_BLOCK_TYPE_EPB  0x00000006  // Enhanced Packet Block

#define ETHERTYPE_EBCOM 0xebc0

typedef struct {
    uint32_t block_type;
    uint32_t block_total_length;
} pcapng_block_header_t;

// Interface Description Block
typedef struct {
    pcapng_block_header_t header;
    uint16_t link_type;
    uint16_t reserved;
    uint32_t snap_len;
} pcapng_idb_t;

// Enhanced Packet Block
typedef struct {
    pcapng_block_header_t header;
    uint32_t interface_id;
    uint32_t timestamp_high;
    uint32_t timestamp_low;
    uint32_t captured_len;
    uint32_t packet_len;
} pcapng_epb_t;

uint32_t ebcom_packet_count = 0;
uint32_t other_packet_count = 0;
uint32_t total_packet_count = 0;
uint32_t matched_pkts = 0;
uint32_t total_pkts = 0;
uint16_t link_type = 0;

int is_ebcom_packet(const uint8_t *packet_data, uint32_t packet_len)
{
    if (packet_len < sizeof(struct ether_header)) {
        return 0;
    }

    struct ether_header *eth_header = (struct ether_header *)packet_data;

    uint16_t ether_type1 = ntohs(eth_header->ether_type);
    uint16_t ether_type2 = ntohs(*(uint16_t *)(packet_data + 16));

    return (ether_type1 == ETHERTYPE_EBCOM) || (ether_type2 == ETHERTYPE_EBCOM);
}

#define MAX_SIZE 5000

uint32_t is_ebcom(const char *file)
{
    uint16_t eth_type;
    eth_type = ntohs(*(uint16_t *)(file + 16 + sizeof(pcapng_epb_t) - sizeof(
                                       pcapng_block_header_t)));
    return eth_type == ETHERTYPE_EBCOM;
}

void compare(const char *filename, const char *record)
{
    FILE *file = fopen(filename, "rb");
    if (!file) {
        perror("Failed to open file");
        return;
    }

    FILE *record_file = fopen(record, "rb");
    if (!record_file) {
        perror("Failed to open file");
        return;
    }

    printf("Comparing PCAPNG file: %s %s\n", filename, record);

    char *f1;
    char *f2;

    f1 = (char *)malloc(MAX_SIZE);
    f2 = (char *)malloc(MAX_SIZE);

    memset(f1, 0, MAX_SIZE);
    memset(f2, 0, MAX_SIZE);


    printf(".");
    while (!feof(file) && !feof(record_file)) {
        pcapng_block_header_t bh1;
        pcapng_block_header_t bh2;
        if (fread(&bh1, sizeof(pcapng_block_header_t), 1, file) != 1) {
            if (feof(file)) break;
            perror("Failed to read block header");
            break;
        }
        if (fread(&bh2, sizeof(pcapng_block_header_t), 1, record_file) != 1) {
            if (feof(file)) break;
            perror("Failed to read block header");
            break;
        }

        if (bh1.block_total_length > MAX_SIZE - 1) {
            printf("The frame size is too big\n");
            goto fail_exit;
        }

        /*Read original file*/
        fread(f1, bh1.block_total_length - sizeof(pcapng_block_header_t), 1, file);

        /*Read recorded file*/
        fread(f2, bh2.block_total_length - sizeof(pcapng_block_header_t), 1,
              record_file);

        while ((!is_ebcom(f1) || (bh1.block_type != PCAPNG_BLOCK_TYPE_EPB)) &&
               !feof(file)) {
            fread(&bh1, sizeof(pcapng_block_header_t), 1, file);
            fread(f1, bh1.block_total_length - sizeof(pcapng_block_header_t), 1, file);
        }

        while((!is_ebcom(f2) || (bh2.block_type != PCAPNG_BLOCK_TYPE_EPB)) &&
              !feof(record_file)) {
            fread(&bh2, sizeof(pcapng_block_header_t), 1, record_file);
            fread(f2, bh2.block_total_length - sizeof(pcapng_block_header_t), 1,
                  record_file);
        }


        if (feof(file))
            goto fail_exit;

        total_pkts++;
        /* Skip header */
        if(!strncmp(f1 + 20, f2 + 20, bh1.block_total_length - 32)) {
            matched_pkts++;
        } else {
            printf("Find mismatched frames\n");
            goto fail_exit;
        }
        if (!(total_pkts % 100000)) {
            printf(".");
            fflush(stdout);
        }
    }

fail_exit:
    printf("Done.\n");
    free(f1);
    free(f2);

    fclose(file);
    fclose(record_file);
}

int main(int argc, char *argv[])
{
    if (argc != 3) {
        printf("Usage: %s <original pcapng> <recorded pcapng>\n", argv[0]);
        return 1;
    }

    compare(argv[1], argv[2]);

    printf("Result:\n");
    printf("\tMatched Pkts: %u\n", matched_pkts);
    printf("\tTotal Pkts: %u\n", total_pkts);

    return 0;
}
