# C/C++ SDS dependency

The SDS code is GPL-3.0-only. It uses [yyjson](https://github.com/ibireme/yyjson),
a separate MIT-licensed dependency; its [unmodified MIT notice](LICENSE-yyjson.txt)
is retained here for attribution. yyjson source and headers are no longer vendored.

Clients supply `yyjson.h` on their include path and link yyjson compiled as C.
The tested version is **0.12.0**, upstream commit
`8b4a38dc994a110abaec8a400615567bd996105f`.
The public `sds.h` uses `<yyjson.h>`; no repository-relative vendor include is needed.
The SDS C API, C++ linkage and ownership contract are unchanged.

The repository's cloud build fetches that commit into ignored `.novc/` scratch using
`py/main_sds_yyjson.py fetch`, then checks the source, header and license byte lengths
and SHA-256 values in [the tracked pin](../native/sds/yyjson-pin.json). The maintained native
C/C++ build and C-mode port check verify the pin again. Missing or altered files fail;
an existing invalid cache is never silently overwritten or accepted.
See [the client/build guide](../doc/sds-language-ports.md) for commands and limits.
