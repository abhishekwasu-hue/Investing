#!/bin/sh
# AMW wrapper around the official ClamAV entrypoint (/init).
# Problem found by CI: /init starts the signature updater and clamd IN PARALLEL, so clamd came up on the (possibly weeks-old) signatures baked into
# the image and the first downloaded update was never loaded ("Clamd was NOT notified"). With AMW_REQUIRE_CLEAN_SCAN the freshness gate then
# (correctly) refused to scan. Fix: update the signatures ONCE, synchronously, BEFORE clamd starts (integrity test stays ON; clamd is not running yet,
# so the memory peak of the test does not add to clamd's own), then hand over to the official entrypoint unchanged.
set -u
if [ -r /etc/clamav/freshclam.conf ]; then
  sed -e 's|^\(NotifyClamd \)|#\1|' /etc/clamav/freshclam.conf > /tmp/freshclam_amw.conf   # clamd is not up yet: nobody to notify
  if freshclam --foreground --stdout --config-file=/tmp/freshclam_amw.conf; then echo "AMW: signatures updated before clamd start"
  else echo "AMW: initial signature update FAILED; clamd will start with the image signatures and AMW fails closed if they are older than the allowed age"; fi
  rm -f /tmp/freshclam_amw.conf
fi
exec /init "$@"
