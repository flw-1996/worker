CURRENT_SHELL_EXE="$(ps -hp $$ | awk 'match($5, /[aA-zZ]*+sh/) { print substr($5, RSTART, RLENGTH) }')"
CURRENT_PATH=$(pwd)
HOOKS_PATH="$CURRENT_PATH"/env_support/hooks
OTHER_CONFIG_PATH="$CURRENT_PATH"/env_support/other_config
XE_ENV_PROXY="--proxy http://10.163.193.8:8080 -i https://pypi.tuna.tsinghua.edu.cn/simple"
CODECHECKER_PATH="$CURRENT_PATH/codechecker-env"

if [ "$CURRENT_SHELL_EXE" == "bash" ] && [ $BASH_SOURCE != $0 ]; then
    #echo "ok... running source'd script from bash..."
    :
elif [ "$CURRENT_SHELL_EXE" == "sh" ] && [ $BASH_SOURCE != $0 ]; then
    #echo "ok... running source'd script from dash..."
    :
elif [ "$CURRENT_SHELL_EXE" == "zsh" ] && [ "." != $0 ]; then
    echo "Info: Experimental compilance support for ZSH"
else
    echo "Error: must source script from sh/bash/zsh, cannot just execute..."
    return 1
fi

# Replace commit hooks
rsync -qrp "$HOOKS_PATH/" "`git rev-parse --git-dir`/hooks"

# Check the support submodule.
if [ ! -d "$OTHER_CONFIG_PATH" ]; then
    git submodule init env_support/other_config
    git submodule update env_support/other_config
fi

# Clone CodeChecker for code analysis
if [ ! -d "$CODECHECKER_PATH" ]; then
    # WHSD server
    python3 -m venv codechecker-env
    source $CODECHECKER_PATH/bin/activate
    if [ "$(hostname)" = "xe" ]; then
        pip3 install $XE_ENV_PROXY codechecker
    else
        pip3 install codechecker
    fi
    deactivate
else
    echo "CodeChecker is already existed."
fi