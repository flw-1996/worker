"""
GTMS API Client — stateless HTTP operations only.
All session/state management is handled by AgentGtms service layer.
"""

import os
import re
import requests
import urllib3
from typing import Optional, Dict, List
from urllib.parse import quote

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

GTMS_BASE_URL = "https://gtms.lmera.ericsson.se"
PROJECT = "BNEW"
REPORT_UUID = "cc12fd02-686b-4f16-84a5-8418a05d127b"


class GTMSClient:
    def __init__(self, verify_ssl: bool = False):
        self.base_url = GTMS_BASE_URL
        self.ssl_verify = verify_ssl
        self.session = requests.Session()
        self.auth_token: Optional[str] = None

    def login(self, username: str, password: str) -> bool:
        try:
            resp = self.session.post(
                f"{self.base_url}/api/auth/login",
                headers={"accept": "application/json", "Content-Type": "application/json"},
                json={"login": username, "password": password},
                verify=self.ssl_verify,
                timeout=30
            )
            if resp.status_code == 200:
                self.auth_token = resp.headers.get("Authorization")
                return bool(self.auth_token)
            return False
        except Exception:
            return False

    def _auth_headers(self) -> Dict:
        return {"accept": "application/json", "Authorization": self.auth_token}

    def search_solution_packages(self, search_term: str = "", page: int = 1, size: int = 100) -> Optional[Dict]:
        params = {"page": page, "size": size}
        if search_term:
            params["search"] = search_term
        try:
            resp = self.session.get(
                f"{self.base_url}/api/cas/fpt-solution-packages/projects/{PROJECT}/paginated",
                headers=self._auth_headers(),
                params=params,
                verify=self.ssl_verify,
                timeout=30
            )
            if resp.status_code != 200:
                return None
            raw = resp.json()
            if "data" in raw:
                meta = raw.get("meta", {})
                return {
                    "content": raw.get("data", []),
                    "totalElements": meta.get("totalItems", 0),
                    "totalPages": max(1, (meta.get("totalItems", 0) + meta.get("itemPerPage", 100) - 1) // meta.get("itemPerPage", 100)),
                    "number": meta.get("currentPage", 1)
                }
            return raw
        except Exception:
            return None

    def fetch_sp_coverage(self, sp_id: str) -> Optional[Dict]:
        sp_encoded = quote(sp_id, safe="") if "%" not in sp_id else sp_id
        try:
            resp = self.session.get(
                f"{self.base_url}/api/mtv/reports/coverage/{REPORT_UUID}?solutionPackage={sp_encoded}",
                headers=self._auth_headers(),
                verify=self.ssl_verify,
                timeout=30
            )
            if resp.status_code != 200:
                return None
            data = resp.json()
            return data.get("data", data)
        except Exception:
            return None

    def fetch_sp_test_case_list(self, sp_id: str) -> Optional[List]:
        sp_encoded = quote(sp_id, safe="") if "%" not in sp_id else sp_id
        try:
            resp = self.session.get(
                f"{self.base_url}/api/mtv/reports/sp-tc-list/{REPORT_UUID}?solutionPackage={sp_encoded}",
                headers=self._auth_headers(),
                verify=self.ssl_verify,
                timeout=30
            )
            if resp.status_code != 200:
                return None
            data = resp.json()
            if isinstance(data, list):
                return data
            if "data" in data and isinstance(data["data"], list):
                return data["data"]
            return data
        except Exception:
            return None

    def fetch_test_case_detail(self, tc_id: str) -> Optional[Dict]:
        try:
            resp = self.session.get(
                f"{self.base_url}/api/tcm/test-cases/{tc_id}",
                headers=self._auth_headers(),
                verify=self.ssl_verify,
                timeout=30
            )
            if resp.status_code != 200:
                return None
            data = resp.json()
            if "data" in data:
                tc = data["data"]
                return tc.get("attributes", tc)
            return data
        except Exception:
            return None

    @staticmethod
    def clean_html(text: str) -> str:
        text = re.sub(r"<br\s*/?>", "\n", text)
        text = re.sub(r"<[^>]+>", "", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()

    @staticmethod
    def get_field(fields: list, name: str) -> str:
        for f in fields:
            if f.get("name") == name:
                val = f.get("value", "")
                if isinstance(val, list):
                    parts = []
                    for item in val:
                        if isinstance(item, dict):
                            parts.append(f"{item.get('id', '')} - {item.get('itemName', '')}")
                        else:
                            parts.append(str(item))
                    return ", ".join(parts)
                return str(val)
        return ""
