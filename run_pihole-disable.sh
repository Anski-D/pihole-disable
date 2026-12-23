#!/usr/bin/env bash
# === USER INPUTS ===
LOG=.pihole-disable.log
PORT=5000
WEB_SERVER=.venv/bin/gunicorn
# ===================

if [ -n "$1" ]
then
  PORT=$1
fi

echo "======================" | tee -a $LOG
echo "=== PIHOLE-DISABLE ===" | tee -a $LOG
echo "======================" | tee -a $LOG

echo "Starting script" | tee -a $LOG
$WEB_SERVER "pihole_disable.main:app" -b 0.0.0.0:"$PORT" -p .pid >> $LOG 2>&1 &
echo "Running on port $PORT under process $!" | tee -a $LOG
echo -e "Use $PWD/stop_pihole_disable.sh to terminate\n" | tee -a $LOG

exit 0
