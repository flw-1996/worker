#!/bin/bash

for i in {0..3}; do
  sudo tee /etc/systemd/system/ollama-gpu$i.service << EOF
[Unit]
Description=Ollama Service(GPU $i)
After=network-online.target

[Service]
Environment="CUDA_VISIBLE_DEVICES=$i"
Environment="OLLAMA_HOST=0.0.0.0:$((11434+$i))"
ExecStart=/usr/bin/ollama serve
User=ollama
Group=ollama
Restart=always
RestartSec=3
Environment="PATH=$PATH"

[Install]
WantedBy=multi-user.target
EOF
done
