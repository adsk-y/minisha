CC ?= cc
CFLAGS ?= -std=c11 -O2 -Wall -Wextra -Werror

all: minisha-cli

minisha-cli: main.c sha256.c sha256.h
	$(CC) $(CFLAGS) -o $@ main.c sha256.c

test: minisha-cli
	python3 -m unittest discover -v

clean:
	rm -f minisha-cli

.PHONY: all test clean
