"""
EricAI SSO Background Login Worker
Spawned by ericai_token_check.py.
Captures device code, writes to a file for the parent to send email,
then waits for user to complete login (up to 15 min).
"""
import sys
import os
import signal
import json

signal.alarm(1200)  # 20 min timeout

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../solu_agent"))

work_dir = sys.argv[1] if len(sys.argv) > 1 else os.getcwd()
device_code_file = sys.argv[2] if len(sys.argv) > 2 else ""

os.chdir(work_dir)

# Write device code info to file for parent process
_device_code_info = {}

def _capture_and_save(verification_uri, user_code, expires_on):
    _device_code_info['uri'] = verification_uri
    _device_code_info['code'] = user_code
    if device_code_file:
        with open(device_code_file, "w") as f:
            json.dump({"uri": verification_uri, "code": user_code}, f)
    print(f"[worker] Device Code: {user_code}, URL: {verification_uri}")

import ericai.sso_auth as sso_auth
sso_auth.print_device_code_callback = _capture_and_save

from ericai.sso_auth import get_token

try:
    token = get_token(failOnInteractiveLogin=False)
    print(f"[worker] Login successful for {work_dir}")
except Exception as e:
    print(f"[worker] Login failed for {work_dir}: {e}")
finally:
    # Clean up device code file
    if device_code_file and os.path.exists(device_code_file):
        os.remove(device_code_file)
