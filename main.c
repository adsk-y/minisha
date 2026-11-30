#include "sha256.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    FILE *input = stdin;
    uint8_t *data;
    uint8_t digest[32];
    size_t cap = 8192, len = 0, got;
    size_t i;

    if (argc > 2 || (argc == 2 && strcmp(argv[1], "--help") == 0)) {
        fprintf(stderr, "usage: minisha-cli [FILE|-]\n");
        return argc == 2 ? 0 : 2;
    }

    if (argc == 2 && strcmp(argv[1], "-") != 0) {
        input = fopen(argv[1], "rb");
        if (input == NULL) {
            perror(argv[1]);
            return 1;
        }
    }

    data = (uint8_t *)malloc(cap);
    if (data == NULL) {
        fprintf(stderr, "out of memory\n");
        return 1;
    }

    while ((got = fread(data + len, 1, cap - len, input)) > 0) {
        len += got;
        if (len == cap) {
            uint8_t *bigger;
            cap *= 2;
            bigger = (uint8_t *)realloc(data, cap);
            if (bigger == NULL) {
                fprintf(stderr, "out of memory\n");
                free(data);
                return 1;
            }
            data = bigger;
        }
    }
    if (ferror(input)) {
        perror("read");
        free(data);
        return 1;
    }
    if (input != stdin) {
        fclose(input);
    }

    minisha_sha256(data, len, digest);
    for (i = 0; i < 32; i++) {
        printf("%02x", digest[i]);
    }
    putchar('\n');

    free(data);
    return 0;
}
