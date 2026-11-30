#ifndef MINISHA_SHA256_H
#define MINISHA_SHA256_H

#include <stddef.h>
#include <stdint.h>

/* Compute SHA-256 of len bytes; out must point to at least 32 bytes. */
void minisha_sha256(const uint8_t *data, size_t len, uint8_t out[32]);

#endif
