#!/bin/bash
docker exec -it namenode hdfs dfs -mkdir -p /logistics
docker exec -it namenode hdfs dfs -put /data/smart_logistics.csv /logistics/
docker exec -it namenode hdfs dfs -ls /logistics
