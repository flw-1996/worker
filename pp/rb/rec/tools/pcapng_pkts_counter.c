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

void count_ebcom_packets(const char *filename)
{
    FILE *file = fopen(filename, "rb");
    if (!file) {
        perror("Failed to open file");
        return;
    }

    printf("Parsering file: %s\n", filename);

    while (!feof(file)) {
        pcapng_block_header_t block_header;

        if (fread(&block_header, sizeof(pcapng_block_header_t), 1, file) != 1) {
            if (feof(file)) break;
            perror("Failed to read block header");
            break;
        }

        total_packet_count++;

        switch (block_header.block_type) {
        case PCAPNG_BLOCK_TYPE_SHB: {
            other_packet_count++;
            fseek(file, block_header.block_total_length - sizeof(pcapng_block_header_t),
                  SEEK_CUR);
            break;
        }

        case PCAPNG_BLOCK_TYPE_IDB: {
            other_packet_count++;
            pcapng_idb_t idb;
            if (fread((char *)&idb + sizeof(pcapng_block_header_t),
                      sizeof(idb) - sizeof(pcapng_block_header_t), 1, file) != 1) {
                perror("Failed to read IDB");
                break;
            }

            link_type = ntohs(idb.link_type);

            fseek(file, block_header.block_total_length - sizeof(idb), SEEK_CUR);
            break;
        }

        case PCAPNG_BLOCK_TYPE_EPB: {
            pcapng_epb_t epb;
            if (fread((char *)&epb + sizeof(pcapng_block_header_t),
                      sizeof(epb) - sizeof(pcapng_block_header_t), 1, file) != 1) {
                perror("Failed to read EPB");
                break;
            }

            uint32_t data_len = epb.captured_len;
            uint8_t *packet_data = malloc(data_len);
            if (!packet_data) {
                perror("Failed to alloc memory");
                break;
            }

            if (fread(packet_data, 1, data_len, file) != data_len) {
                perror("Failed to read data");
                free(packet_data);
                break;
            }

            if (is_ebcom_packet(packet_data, data_len)) {
                ebcom_packet_count++;
            } else {
                other_packet_count++;
            }


            free(packet_data);


            fseek(file, block_header.block_total_length - sizeof(epb) - epb.captured_len,
                  SEEK_CUR);
            break;
        }

        default:
            fseek(file, block_header.block_total_length - sizeof(pcapng_block_header_t),
                  SEEK_CUR);
            break;
        }
    }

    fclose(file);
}

int main(int argc, char *argv[])
{
    if (argc != 2) {
        printf("Usage: %s <pcapng file>\n", argv[0]);
        return 1;
    }

    count_ebcom_packets(argv[1]);

    printf("Result:\n");
    printf("\tNum of EBCOM: %u\n", ebcom_packet_count);
    printf("\tOther: %u\n", other_packet_count);
    printf("\tTotal: %u\n", total_packet_count);

    return 0;
}
