
# venv
python3 -m venv .ad
source .ad/bin/activate
## execute within .ad
pip install aider-chat --proxy http://10.163.193.8:8080 -i https://pypi.tuna.tsinghua.edu.cn/simple



# Global

## execute within globally

sudo snap install ollama
pip install aider-chat --proxy http://10.163.193.8:8080 -i https://pypi.tuna.tsinghua.edu.cn/simple
export OLLAMA_API_BASE=http://10.163.233.107:11434
aider --model ollama_chat/codellama:70b
aider --model ollama_chat/deepseek-r1:32b --vim
