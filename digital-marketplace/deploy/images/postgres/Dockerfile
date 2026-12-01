# Thin derivative of the official image: (1) applies the Alpine security updates published since the official image was last rebuilt;
# (2) removes `gosu` — a Go binary compiled with an old Go standard library that carries many CVEs — and runs the server directly as the
# unprivileged `postgres` user (uid 70). The upstream entrypoint only calls gosu when it starts as root to drop privileges, so with USER postgres
# it is never needed. A fresh named volume inherits the image's directory ownership, so initdb works without root.
FROM postgres:16-alpine
RUN apk upgrade --no-cache && rm -f /usr/local/bin/gosu
USER postgres
