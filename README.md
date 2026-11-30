# minisha

A small **polyglot** project: SHA-256 is implemented from scratch in C (no libraries
beyond the C standard library), and a thin Python wrapper exposes it as `hexdigest()`.
The Python tests compare every result with the standard `hashlib.sha256`.

## Build and test

```sh
make
make test
```

`make` compiles `main.c` and `sha256.c` with `-std=c11 -Wall -Wextra -Werror`.

## Use the CLI

```sh
printf abc | ./minisha-cli -
# ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad

./minisha-cli path/to/file.bin
```

## Use from Python

```python
from minisha import hexdigest

print(hexdigest(b"abc"))
```

The wrapper calls the compiled binary, so run `make` first.

## Scope

This is a compact teaching implementation, not a audited cryptographic library.
Use `hashlib` for real security work.

## License

MIT — see [LICENSE](LICENSE).
