#!/bin/bash
# PREREG252: gate P / E first, then Part A. Launched as: setsid timeout 660 ./runAll.sh (own process group).
s=$(date +%s); ./runP.sh > runP.log 2>&1; echo "P done $(( $(date +%s)-s ))s" >> stage.txt
./runA.sh > runA.log 2>&1; echo "A done $(( $(date +%s)-s ))s" >> stage.txt
