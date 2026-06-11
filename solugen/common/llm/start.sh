#!/bin/bash

export OLLAMA_HOST=http://0.0.0.0:11434
export OLLAMA_CONTEXT_LENGTH=131072
export OLLAMA_KEEP_ALIVE=5m
nohup ollama serve > serve.log 2>&1 &
echo "'ollama serve' log is serve.log"
