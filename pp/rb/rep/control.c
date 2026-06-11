#include <zmq.h>

#include <stdio.h>

#include <string.h>

#include <stdlib.h>

#include <unistd.h>

#include <sys/time.h>

#include <time.h>

#define MAX_LINE_LENGTH 256

#define MAX_LOG_SIZE 2048

#define MAX_CLIENTS 100  // max client number

#define INITIAL_ENTRIES 1000

typedef struct {

    char ip[24];

    int port;

    int sfn;

    char du_timestamp[128];

} AllocIndInfo;

// check identy  exist or not

int is_identity_exist(char client_ids[][50], int count, const char *identity) {

    for (int i = 0; i < count; i++) {

        if (strcmp(client_ids[i], identity) == 0) {

            return 1; // exist

        }

    }

    return 0; // not exist 

}

// record log message

void log_message(const char *message) {


    FILE *log_file = fopen("control.log", "a");

    if (log_file) {

        fprintf(log_file, "%s\n", message);

        fclose(log_file);

    }

}

int main(int argc, char *argv[]) {

    if (argc != 2) {

        printf("Usage: %s <control_file>\n", argv[0]);

        return -1;

    }

    const char *filename = argv[1];

    char control_ip[24] = {0};

    sscanf(filename, "%[^_]", control_ip); // get control IP from file name

    log_message("Control IP:");

    log_message(control_ip);

    // initialize ZeroMQ

    void *context = zmq_ctx_new();

    void *router = zmq_socket(context, ZMQ_ROUTER);

    char bind_address[50];

    snprintf(bind_address, sizeof(bind_address), "tcp://%s:5555", control_ip);

    if (zmq_bind(router, bind_address) != 0) {

        log_message("Error: Failed to bind socket.");

        return -1;

    }

    log_message("Central Control is running and waiting for messages...");

    // read control file

    AllocIndInfo *entries = malloc(INITIAL_ENTRIES*sizeof(AllocIndInfo));
    if(!entries)
    {
        log_message("Failed to allocate memory for entries");
        return -1;
    }

    int max_entries = INITIAL_ENTRIES;
    int total_entries = 0;

    char client_ids[MAX_CLIENTS][50]; // client identity(IP:Port)

    int num_clients = 0; // real client number

    FILE *file = fopen(filename, "r");

    if (!file) {

        log_message("Failed to open control file");

        return -1;

    }

    char line[MAX_LINE_LENGTH];

    while (fgets(line, sizeof(line), file)) {

        if(total_entries >= max_entries)
        {
            max_entries *=2;
            AllocIndInfo *new_entries = realloc(entries,max_entries *sizeof(AllocIndInfo));
            if(!new_entries)
            {
                log_message("Failed to reallocate entries array");
                free(entries);
                fclose(file);
                return -1;

            }
            entries = new_entries;
        }

        log_message("line:");

        log_message(line);

        int parseResult = sscanf(line, "IP:%[^,],Port:%d,SFN:%d,DuTimestamp:%[^,]",entries[total_entries].ip,&entries[total_entries].port,&entries[total_entries].sfn,entries[total_entries].du_timestamp);

        if (parseResult == 4) {

            log_message("parse OK!");

            char log_entry[MAX_LOG_SIZE];

            snprintf(log_entry, sizeof(log_entry), "IP:%s,PORT:%d,SFN:%d,DuTimestamp:%s",

                     entries[total_entries].ip, entries[total_entries].port,

                     entries[total_entries].sfn, entries[total_entries].du_timestamp);

            log_message(log_entry);

            // construct client identiry

            char identity[50];

            snprintf(identity, sizeof(identity), "%s:%d",

                     entries[total_entries].ip, entries[total_entries].port);
 
            // check and add not duplicate identity

            if (!is_identity_exist(client_ids, num_clients, identity)) {

                strcpy(client_ids[num_clients], identity);

                num_clients++;

                char client_log[MAX_LOG_SIZE];

                snprintf(client_log, sizeof(client_log), 

                        "New client added: %s, total clients: %d", 

                        identity, num_clients);

                log_message(client_log);

            }

            total_entries++;

        } else {

            char error_message[MAX_LOG_SIZE];

            snprintf(error_message, sizeof(error_message),

                    "parse error! parseResult: %d", parseResult);

            log_message(error_message);

        }

    }

    fclose(file);

    // record the final client

    char count_msg[MAX_LOG_SIZE];

    snprintf(count_msg, sizeof(count_msg), "Total unique clients: %d", num_clients);

    log_message(count_msg);

    for(int i = 0;i<num_clients;i++)
    {
    char log_msg[64];
    snprintf(log_msg, sizeof(log_msg), " clients: %s", client_ids[i]);

    log_message(log_msg);

    }

    // waiting for all client connect

    int connected_clients = 0;

    while (connected_clients < num_clients) {

        char identity[64] = "";

        zmq_recv(router, identity, 63, 0);

        identity[63] = '\0';

        zmq_recv(router, NULL, 0, 0); // ignor null message

        if (is_identity_exist(client_ids, num_clients, identity)) {

            log_message("Client connected:");

            log_message(identity);

            connected_clients++;

            char conn_msg[MAX_LOG_SIZE];

            snprintf(conn_msg, sizeof(conn_msg),

                    "Connected clients: %d/%d",

                    connected_clients, num_clients);

            log_message(conn_msg);

        } else {

            log_message("Rejected client (invalid identity):");

            log_message(identity);

        }

    }

    // process data 

    struct timeval start, end;

    for (int i = 0; i < total_entries; i++) {

        char log_entry[MAX_LOG_SIZE];

        snprintf(log_entry, sizeof(log_entry),

                "client ip: %s, client port: %d, SFN: %d",

                entries[i].ip, entries[i].port, entries[i].sfn);

        log_message(log_entry);

        int current_sfn = entries[i].sfn;

        int next_sfn = (i + 1 < total_entries) ? entries[i + 1].sfn : current_sfn;

        int sleep_time = 0;

        if (current_sfn > next_sfn) {

            sleep_time = (1024 + next_sfn - current_sfn) * 10;

        } else {

            sleep_time = (next_sfn - current_sfn) * 10;

        }

        char message[MAX_LOG_SIZE];

        snprintf(message, sizeof(message), "SFN: %3d, DuTimeStamp: %s",

                entries[i].sfn, entries[i].du_timestamp);

        char client_address[50];

        snprintf(client_address, sizeof(client_address), "%s:%d",

                entries[i].ip, entries[i].port);

        // sent message 

        zmq_send(router, client_address, strlen(client_address), ZMQ_SNDMORE);

        zmq_send(router, message, strlen(message), 0);

        char sent_log[MAX_LOG_SIZE];

        snprintf(sent_log, sizeof(sent_log), "Sent to %s: %s",

                client_address, message);

        log_message(sent_log);

        if (current_sfn != next_sfn) {

            usleep(sleep_time * 1000);

        }

    }

    // release resource
    free(entries);
    entries = NULL;
    zmq_close(router);

    zmq_ctx_destroy(context);

    return 0;

}
