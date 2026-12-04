# Mock TLS certificates — TEST ONLY

Generated for the `dev` stand. They trust nothing outside this folder.

- `ca.pem` / `ca.key` — mock CA that signed both certs below.
- `server.pem` / `server.key` — server cert for `localhost` / `127.0.0.1`, for a local HTTPS mock.
- `client.pem` / `client.key` — client cert (mTLS), presented by the tests.

Valid until December 2036, no passphrase on the keys.

Never install `ca.pem` into a system or pip trust store, never reuse these keys
outside local tests. If this repository becomes public, regenerate or ignore them.
