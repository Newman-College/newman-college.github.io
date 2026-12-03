#!/bin/sh
# Stand-in for sendmail during local tests: appends each message to $MAIL_LOG (default /tmp/newman-mail.log)
{ echo "=== $(date -u +%FT%TZ) args: $*"; cat; echo; } >> "${MAIL_LOG:-/tmp/newman-mail.log}"
