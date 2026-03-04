#!/bin/bash
LOG_FILE=../logs/app.log
for i in {1..10}
do
    echo "Log entry $i at $(date)" >> $LOG_FILE
    sleep 1
done
echo "Log generation complete"
