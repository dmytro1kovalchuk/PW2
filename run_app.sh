#!/bin/bash

IMAGE_NAME="fastapi-server"
CONTAINER_NAME="fastapi-container"
PORT="8000"
HOST_DATA_PATH="$(pwd)/data"


mkdir -p "$HOST_DATA_PATH"

docker build -t $IMAGE_NAME .
docker stop $CONTAINER_NAME
docker rm $CONTAINER_NAME

docker run -d --name $CONTAINER_NAME -p $PORT:$PORT -v $HOST_DATA_PATH:/app/data $IMAGE_NAME
  
