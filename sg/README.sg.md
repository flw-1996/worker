
# Use EricAI with updating .aider.conf.yml as below,

Refer to file `.aider.conf.ericai.yml` for details

# Use ELI with updating .aider.conf.yml as below,

  ## Specify the OpenAI API key
  #openai-api-key: <replace with your ELI API key here>
  ## Specify the api base url
  #openai-api-base: https://gateway.eli.gaia.gic.ericsson.se/api/openai/v1


# How to build eSoluGen?

  (.v312) PS C:\work\src\eteams\sg> uv pip install build twine
  (.v312) PS C:\work\src\eteams\sg> python -m build

 # How to install eSoluGen?

  PS C:\work\src\eteams\sg>pip install C:\work\src\eteams\sg\dist\esgcli-0.1.dev16+gfa4506e.d20250801-py3-none-any.whl

# How to tag a new version and push?

For example,

```
  git tag -a v0.2 -m"Release v0.2"
  git push origin refs/tags/v0.2
```

#  Powershell tips

  Get-ChildItem -Directory -Recurse | Where-Object { $_.Name -like "*esgcli*" }
  Get-Command pip


## not digitally signed

  PS C:\work\src\trymcp\state-transfer> node -v
  v22.18.0
  PS C:\work\src\trymcp\state-transfer> npm -V
  npm: File C:\work\tools\node-v22.18.0-win-x64\npm.ps1 cannot be loaded. The file C:\work\tools\node-v22.18.0-win-x64\npm.ps1 is not digitally signed. You cannot run this script on the current system. For more information about running scripts and setting execution policy, see about_Execution_Policies at https://go.microsoft.com/fwlink/?LinkID=135170.
  PS C:\work\src\trymcp\state-transfer> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass