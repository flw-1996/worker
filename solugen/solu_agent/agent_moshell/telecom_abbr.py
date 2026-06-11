"""Telecom abbreviation dictionary for query rewriting.

abbreviations.json is a local copy from agent_mum/abbreviations.json.
"""
import json
import os

_abbr_path = os.path.join(os.path.dirname(__file__), 'abbreviations.json')

with open(_abbr_path, 'r', encoding='utf-8') as _f:
    TELECOM_ABBR: dict = json.load(_f)
