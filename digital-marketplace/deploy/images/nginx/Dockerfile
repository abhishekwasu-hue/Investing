# Thin derivative of the official image: applies the Alpine security updates published since the official image was last rebuilt, so the
# image gate (scripts/image_security_gate.sh) sees no fixable HIGH/CRITICAL findings. No other change.
FROM nginx:stable-alpine
RUN apk upgrade --no-cache
