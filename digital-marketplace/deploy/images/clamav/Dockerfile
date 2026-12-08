# Thin derivative of the official image: (1) applies the Alpine security updates published since the official image was last rebuilt, so the
# image gate (scripts/image_security_gate.sh) sees no fixable HIGH/CRITICAL findings; (2) updates the virus signatures BEFORE clamd starts
# (see amw-entrypoint.sh for why). No other change.
FROM clamav/clamav:1.5
RUN apk upgrade --no-cache
COPY amw-entrypoint.sh /usr/local/bin/amw-entrypoint.sh
RUN chmod 755 /usr/local/bin/amw-entrypoint.sh
ENTRYPOINT ["/usr/local/bin/amw-entrypoint.sh"]
