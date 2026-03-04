#!/bin/bash

LOG_DIR=../logs
BACKUP_DIR=../backup

mkdir -p $BACKUP_DIR

cp $LOG_DIR/*.log $BACKUP_DIR/

echo "Backup completed at $(date)"
