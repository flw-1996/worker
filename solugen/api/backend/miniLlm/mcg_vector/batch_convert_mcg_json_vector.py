#!/usr/bin/env python3
import requests
import os

def convert_directory(json_dir, output_dir=None, api_url="http://localhost:5000/solu/allminilml6v2_embed_batch"):
    if not os.path.exists(json_dir):
        return
    
    if output_dir is None:
        output_dir = os.path.join(json_dir, "vectors")
    
    try:
        response = requests.post(api_url, json={
            "json_dir": json_dir,
            "output_dir": output_dir
        })
        
        if response.status_code != 200:
            return
        
        result = response.json()
        if "error" in result:
            return
        
    except:
        pass

if __name__ == "__main__":
    if os.name == 'nt':
        json_dir = r"c:\myself\solugen_v2\solu_agent\agent_mcg\knowledge\kiro_cli_format_json"
    else:
        json_dir = "/mnt/c/myself/solugen_v2/solu_agent/agent_mcg/knowledge/kiro_cli_format_json"
    
    convert_directory(json_dir)
