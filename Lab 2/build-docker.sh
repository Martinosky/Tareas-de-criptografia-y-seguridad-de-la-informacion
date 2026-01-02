#!/bin/bash
docker rm -f tel252-lab2-a2
docker build --tag=tel252-lab2-a2 . && \
docker run -p 5000:5000 --rm --name=tel252-lab2-a2 --detach tel252-lab2-a2