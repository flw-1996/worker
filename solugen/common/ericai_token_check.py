"""
EricAI Token Expiry Check Tool
Usage:
  python ericai_token_check.py [all|setup]

Function: Get cached token, decode JWT, check expiry, write info to .env

Two separate concerns:
  1. Crontab interval: how often to check token status
  2. SSO email schedule: 0, 15, 30, 45, 60 min after first detection, then 12h cooldown
"""
import sys
import os
import datetime
import json
import base64
import urllib.request
import ssl

_ssl_ctx = ssl.create_default_context()
_ssl_ctx.check_hostname = False
_ssl_ctx.verify_mode = ssl.CERT_NONE

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../solu_agent"))

from ericai.sso_auth import get_token, decode_token, seconds_until_expiry

EMAIL_RECIPIENTS = "jianguo.ma@ericsson.com mufeng.zhang@ericsson.com"
EMAIL_SENDER = "esolugen-monitor@ericsson.com"
# SSO email schedule: send at 0, 12, 24, 36, 48, 60 min after first detection
SSO_EMAIL_SCHEDULE = [0, 720, 1440, 2160, 2880, 3600]  # seconds from first detection
SSO_COOLDOWN_SEC = 43200  # 12 hours cooldown after all attempts
COOLDOWN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".email_cooldown")

# Capture device code info
_device_code_info = {}

def _capture_device_code_callback(verification_uri, user_code, expires_on):
    _device_code_info['uri'] = verification_uri
    _device_code_info['code'] = user_code
    _device_code_info['expires_on'] = str(expires_on)


def _load_cooldown():
    if os.path.exists(COOLDOWN_FILE):
        with open(COOLDOWN_FILE) as f:
            try:
                return json.loads(f.read())
            except:
                pass
    return {}


def _save_cooldown(cooldown):
    with open(COOLDOWN_FILE, "w") as f:
        f.write(json.dumps(cooldown))


def _should_trigger_sso(label):
    """
    Determine if we should trigger SSO login + send email based on schedule.
    Returns True if it's time to send, False otherwise.
    Schedule: 0, 15, 30, 45, 60 min from first detection, then 12h cooldown.
    """
    cooldown = _load_cooldown()
    now = datetime.datetime.now().timestamp()

    entry = cooldown.get(label, None)
    if entry is None:
        # First detection - trigger immediately
        cooldown[label] = {"first_detected": now, "send_count": 1, "last_sent": now}
        _save_cooldown(cooldown)
        return True

    if isinstance(entry, (int, float)):
        entry = {"first_detected": entry, "send_count": 1, "last_sent": entry}

    first_detected = entry.get("first_detected", 0)
    send_count = entry.get("send_count", 0)
    last_sent = entry.get("last_sent", 0)

    # Invalid state - reset
    if first_detected == 0:
        cooldown[label] = {"first_detected": now, "send_count": 1, "last_sent": now}
        _save_cooldown(cooldown)
        return True

    # All scheduled emails sent, check 12h cooldown
    if send_count >= len(SSO_EMAIL_SCHEDULE):
        if now - last_sent >= SSO_COOLDOWN_SEC:
            # Reset and start new cycle
            cooldown[label] = {"first_detected": now, "send_count": 1, "last_sent": now}
            _save_cooldown(cooldown)
            return True
        return False

    # Check if it's time for the next scheduled email
    elapsed = now - first_detected
    next_trigger_time = SSO_EMAIL_SCHEDULE[send_count]

    if elapsed >= next_trigger_time:
        entry["send_count"] = send_count + 1
        entry["last_sent"] = now
        cooldown[label] = entry
        _save_cooldown(cooldown)
        return True

    return False


def _reset_cooldown(label):
    """Reset cooldown when token is valid again"""
    cooldown = _load_cooldown()
    if label in cooldown:
        del cooldown[label]
        _save_cooldown(cooldown)


def send_email(subject, body):
    """Send email via system mail command"""
    import subprocess
    try:
        proc = subprocess.run(
            ["mail", "-s", subject, "-r", EMAIL_SENDER] + EMAIL_RECIPIENTS.split(),
            input=body, text=True, timeout=10, capture_output=True
        )
        if proc.returncode == 0:
            print(f"   Email sent:")
            print(f"     From: {EMAIL_SENDER}")
            print(f"     To: {EMAIL_RECIPIENTS}")
            print(f"     Subject: {subject}")
            print(f"     Body: {body[:100]}...")
        else:
            print(f"   Email failed: {proc.stderr}")
    except Exception as e:
        print(f"   Email failed: {e}")


def update_env_file(env_path, key, value):
    """Update a key in .env file, append if not found"""
    lines = []
    found = False
    if os.path.exists(env_path):
        with open(env_path, "r") as f:
            lines = f.readlines()

    new_lines = []
    for line in lines:
        if line.startswith(f"{key}="):
            new_lines.append(f"{key}={value}\n")
            found = True
        else:
            new_lines.append(line)

    if not found:
        if new_lines and not new_lines[-1].endswith("\n"):
            new_lines.append("\n")
        new_lines.append(f"{key}={value}\n")

    with open(env_path, "w") as f:
        f.writelines(new_lines)


def check_and_save(work_dir, label, root_dir):
    """Check token in specified directory and save expiry info to .env"""
    if not os.path.isdir(root_dir):
        print(f"⚠️  [{label}] Path not found: {root_dir}, skipping")
        return
    original_dir = os.getcwd()
    os.chdir(root_dir)

    try:
        token = get_token(failOnInteractiveLogin=True)
        payload = decode_token(token)
        exp_timestamp = payload.get("exp", 0)

        expiry_utc = datetime.datetime.fromtimestamp(exp_timestamp, tz=datetime.timezone.utc)
        expiry_local = datetime.datetime.fromtimestamp(exp_timestamp)
        seconds_left = seconds_until_expiry(exp_timestamp)
        hours_left = seconds_left / 3600

        env_path = os.path.join(work_dir, ".env")
        update_env_file(env_path, "ERICAI_TOKEN_EXPIRE_UTC", expiry_utc.isoformat())
        update_env_file(env_path, "ERICAI_TOKEN_EXPIRE_LOCAL", expiry_local.strftime("%Y-%m-%d %H:%M:%S"))
        update_env_file(env_path, "ERICAI_TOKEN_SECONDS_LEFT", str(int(seconds_left)))
        update_env_file(env_path, "ERICAI_TOKEN_CHECK_TIME", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

        if seconds_left <= 0:
            status = f"❌ [{label}] Token expired! (expired at {expiry_local.strftime('%Y-%m-%d %H:%M:%S')})"
            _handle_expired(label, work_dir, root_dir)
        elif hours_left <= 1:
            status = f"⚠️  [{label}] Token expiring soon! {int(seconds_left/60)} min remaining"
        else:
            status = f"✅ [{label}] Token OK, expires: {expiry_local.strftime('%Y-%m-%d %H:%M:%S')} ({hours_left:.1f}h remaining)"
            _reset_cooldown(label)

        print(status)
        print(f"   Written to {env_path}")

    except Exception as e:
        print(f"❌ [{label}] Failed to get token: {e}")
        _handle_expired(label, work_dir, root_dir)
    finally:
        os.chdir(original_dir)


def _handle_expired(label, work_dir, root_dir):
    """Handle expired token: check schedule, trigger SSO, send email"""
    if not _should_trigger_sso(label):
        # Check if in 12h cooldown or waiting for next schedule
        cooldown = _load_cooldown()
        entry = cooldown.get(label, {})
        if not isinstance(entry, dict):
            entry = {}
        send_count = entry.get("send_count", 0)
        if send_count >= len(SSO_EMAIL_SCHEDULE):
            print(f"   All {len(SSO_EMAIL_SCHEDULE)} emails sent, in 12h cooldown")
        else:
            first_detected = entry.get("first_detected", 0)
            now = datetime.datetime.now().timestamp()
            elapsed = now - first_detected
            next_at = SSO_EMAIL_SCHEDULE[send_count]
            remaining = max(0, next_at - elapsed)
            print(f"   Next email in {int(remaining / 60)} min (send_count={send_count}, elapsed={int(elapsed)}s)")
        return

    print(f"   Triggering SSO login...")
    try:
        import subprocess as sp
        import time

        # Spawn worker which generates device code and waits for login
        worker_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ericai_sso_login_worker.py")
        device_code_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), f".device_code_{label}")
        log_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ericai_token.log")
        python_bin = sys.executable

        # Remove stale device code file
        if os.path.exists(device_code_file):
            os.remove(device_code_file)

        log_fd = open(log_file, "a")
        sp.Popen(
            [python_bin, worker_script, root_dir, device_code_file],
            stdout=log_fd,
            stderr=sp.STDOUT,
            start_new_session=True
        )

        # Wait for worker to write device code (up to 20s)
        for _ in range(20):
            if os.path.exists(device_code_file):
                break
            time.sleep(1)

        if os.path.exists(device_code_file):
            with open(device_code_file) as f:
                dc_info = json.load(f)
            uri = dc_info.get("uri", "")
            code = dc_info.get("code", "")

            # Read last token expiry time
            env_path = os.path.join(work_dir, ".env")
            last_expire = ""
            if os.path.exists(env_path):
                with open(env_path) as f:
                    for line in f:
                        if line.startswith("ERICAI_TOKEN_EXPIRE_LOCAL="):
                            last_expire = line.strip().split("=", 1)[1]

            cooldown = _load_cooldown()
            entry = cooldown.get(label, {})
            count = entry.get("send_count", 0) if isinstance(entry, dict) else 0

            msg = (
                f"Hi,\n\n"
                f"EricAI [{label}] token has expired and requires SSO re-login.\n"
                f"(Notification {count}/{len(SSO_EMAIL_SCHEDULE)})\n\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"🌐 Login URL: {uri}\n"
                f"🔑 Verification code: {code}\n"
                f"📅 Last token expired at: {last_expire or 'Unknown'}\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
                f"Steps:\n"
                f"  1. Open the login URL above\n"
                f"  2. Enter the verification code\n"
                f"  3. Confirm login with your Ericsson account\n\n"
                f"Token will be cached automatically after login.\n\n"
                f"If the code above has expired, you can login manually on the server:\n"
                f"  cd {root_dir} && python -c \"from ericai.sso_auth import get_token; get_token()\"\n\n"
                f"-- SoluGen Monitor"
            )
            print(f"   Device Code: {code}, URL: {uri}")
            send_email(f"🔑 EricAI SSO Login Required [{label}] ({count}/{len(SSO_EMAIL_SCHEDULE)})", msg)
            print(f"   Background login worker running for {root_dir}")
        else:
            print(f"   Failed to get device code from worker")
            send_email(f"❌ EricAI Token Expired [{label}]", f"Token expired and auto-login failed.\n\nPlease login manually:\n  cd {root_dir} && python -c \"from ericai.sso_auth import get_token; get_token()\"")
    except Exception as e2:
        print(f"   Login trigger failed: {e2}")
        send_email(f"❌ EricAI Token Expired [{label}]", f"Token expired, auto-login failed: {e2}\n\nPlease login manually:\n  cd {root_dir} && python -c \"from ericai.sso_auth import get_token; get_token()\"")


DEFAULT_TARGETS = [
    ("/workspace/ejiomaa/solugen", "ejiomaa/solugen"),
    ("/workspace/ezhamuf/solugen/solu_rag", "ezhamuf/solu_rag"),
]

TARGETS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".monitor_targets")


def load_targets():
    """Load monitor paths from .monitor_targets file"""
    if os.path.exists(TARGETS_FILE):
        targets = []
        with open(TARGETS_FILE) as f:
            for line in f:
                line = line.strip()
                if line:
                    targets.append((line, os.path.basename(line.rstrip("/"))))
        if targets:
            return targets
    return [(p, l) for p, l in DEFAULT_TARGETS]


def setup_targets():
    """Interactive setup for additional monitor paths"""
    answer = input("Do you want to monitor additional paths? (yes/no): ").strip().lower()
    if answer in ("yes", "y"):
        extra = []
        while True:
            path = input("Enter path (empty line to finish): ").strip()
            if not path:
                break
            extra.append(path)
        if extra:
            with open(TARGETS_FILE, "a") as f:
                f.write("\n".join(extra) + "\n")
            print(f"✅ Added {len(extra)} monitor path(s) to {TARGETS_FILE}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "all"

    if target == "setup":
        setup_targets()
        sys.exit(0)

    print(f"\n========== {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ==========")

    targets = load_targets()

    for path, label in targets:
        print(f"\n--- [{label}] {path} ---")
        check_and_save(path, label, path)
