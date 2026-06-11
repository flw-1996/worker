# How to install eSoluGen?

## 1. Install EricAI if you want to use EricAI for providing LLMs.

Please refer to https://eteamspace.internal.ericsson.com/display/BFSTOS/EricAI for EricAI.

Normally, you could run
```
pip install git+https://gitlabreadaccess:yX-PtEF2e71oj4N2dkEZ@gitlab.internal.ericsson.com/sw-tech/ericai-client.git
```
for installing EricAI into your local Python Windows/Linux environment.

For example, you could find below find below package on Windows after it succeeds,
```
PS C:\Users\eid> pip list | Select-String ericai
ericai                             0.9.5
```

## 2. Install the esgcli whl file that you downloaded, and then install it with pip command.

For example,
```
pip install  esgcli-0.3-py3-none-any.whl
```

## 3. Put the configureation file `.aider.conf.yml` under your home directory `C:\Users\<eid>` on Windows or `/home/<eid>` on Linux

## 4. Put file `model_prices_and_context_window.json` under `C:\Users\<eid>\.aider\caches` on Windows or `/home/<eid>/.aider/caches` on Linux

## 5. Run esgcli command

### If you run eSoluGen CLI upon EricAI

run
```
esgcli --model EricAI/Eri/Qwen3-Coder-480B-A35B-Instruct-FP8
```

Here are more models which can be used to replace above model,

```
  model: EricAI/Eri/Mistral-Nemo-Instruct-2407-CPI-3GPP-241213
  model: EricAI/Qwen/Qwen3-235B-A22B-Thinking-2507-FP8
  model: EricAI/Qwen/Qwen3-Coder-30B-A3B-Instruct
  model: EricAI/Qwen/Qwen3-32B
  model: EricAI/mistralai/Devstral-Small-2507
```

### If you run eSoluGen CLI upon ELI

You could run
```
esgcli --model openai/llama3.1-8b --openai-api-key  <replace-with-your-eli-key>
```