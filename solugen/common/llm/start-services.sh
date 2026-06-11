
sudo systemctl daemon-reload
for i in {0..3}; do
  sudo systemctl enable --now ollama-gpu$i
done

sudo systemctl status ollama-gpu* | grep Active

