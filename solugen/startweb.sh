#!/bin/bash
#bash startweb.sh test 5001
#bash startweb.sh 5001
#bash startweb.sh

APP_NAME="python api/main.py"

stop_process() {
    PIDS=$(pgrep -f "$APP_NAME" | grep -v $$)
    [ -z "$PIDS" ] && return 0
    
    echo "⏳ Stopping: $PIDS"
    kill -s SIGINT $PIDS 2>/dev/null
    for i in $(seq 1 10); do
        sleep 0.5
        REMAINING=$(pgrep -f "$APP_NAME" | grep -v $$)
        [ -z "$REMAINING" ] && return 0
    done
    
    PIDS=$(pgrep -f "$APP_NAME" | grep -v $$)
    [ -n "$PIDS" ] && kill -9 $PIDS 2>/dev/null && echo "⚠️ Force killed: $PIDS"
}

stop_process
rm -f coco.log solugen.log

# Collect and verify DB credentials
ENV_FILE="$(dirname "$0")/.env"
[ -f "$ENV_FILE" ] && export $(grep -E '^SG_DB_(USER|PASSWORD)=' "$ENV_FILE")

while true; do
    if [ -z "$SG_DB_USER" ]; then
        read -rp "MySQL username (SG_DB_USER): " SG_DB_USER
    fi
    if [ -z "$SG_DB_PASSWORD" ]; then
        read -rsp "MySQL password (SG_DB_PASSWORD): " SG_DB_PASSWORD; echo
    fi
    RESULT=$(python -c "
import pymysql
try:
    c = pymysql.connect(host='127.0.0.1', port=3306, user='$SG_DB_USER', password='$SG_DB_PASSWORD', database='db_solugen', connect_timeout=5)
    c.close()
    print('OK')
except Exception as e:
    print('FAIL:' + str(e))
")
    if [[ "$RESULT" == OK ]]; then
        echo "✅ MySQL connection verified."
        export SG_DB_USER SG_DB_PASSWORD
        break
    else
        echo "❌ ${RESULT#FAIL:}"
        echo "Please try again."
        SG_DB_USER=""
        SG_DB_PASSWORD=""
    fi
done

# Save DB credentials to .env
if [ -f "$ENV_FILE" ]; then
    sed -i '/^SG_DB_USER=/d' "$ENV_FILE"
    sed -i '/^SG_DB_PASSWORD=/d' "$ENV_FILE"
else
    touch "$ENV_FILE"
fi
echo "SG_DB_USER=$SG_DB_USER" >> "$ENV_FILE"
echo "SG_DB_PASSWORD=$SG_DB_PASSWORD" >> "$ENV_FILE"
chmod 600 "$ENV_FILE"

if [ "$1" = "test" ]; then
    MODE="test"
    PORT="${2:-5000}"
elif [[ "$1" =~ ^[0-9]+$ ]]; then
    MODE="prod"
    PORT="$1"
else
    MODE="prod"
    PORT="5000"
fi

if [ "$MODE" = "test" ]; then
    echo "ℹ️ Running in test mode (foreground) on port $PORT"
    python api/main.py --port $PORT
else
    if [ -z "$SG_DB_USER" ] || [ -z "$SG_DB_PASSWORD" ]; then
        echo "[ERROR] Production mode requires SG_DB_USER and SG_DB_PASSWORD to be set as environment variables."
        exit 1
    fi
    echo "ℹ️ Running in production mode (background) on port $PORT"
    nohup python api/main.py --port $PORT > solugen.log 2>&1 &
    sleep 1
    echo "✅ Launched API process: $(pgrep -f "$APP_NAME" | grep -v $$) on port $PORT"
fi
