#!/usr/bin/env python3
import requests
import os
import sys

def search(query, vector_dir, top_k=5, api_url="http://localhost:5000/solu/semantic_search_allminilml6v2"):
    try:
        response = requests.post(api_url, json={
            "query": query,
            "top_k": top_k,
            "vector_dir": vector_dir,
            "similarity_threshold": 0.3,
            "exact_match_boost": 0.1,
            "return_scores": True
        })
        
        if response.status_code != 200:
            print(f"API request failed: {response.status_code}")
            sys.exit(1)
        
        return response.json().get('results', [])
    except Exception as e:
        print(f"API connection error: {e}")
        sys.exit(1)

def interactive_search(vector_dir):
    print("=" * 60)
    print("Semantic Search System (all-MiniLM-L6-v2)")
    print("=" * 60)
    print(f"Vector dir: {vector_dir}")
    print("Type 'quit' or 'exit' to quit\n")
    
    while True:
        query = input("Query: ").strip()
        
        if query.lower() in ['quit', 'exit', 'q']:
            break
        
        if not query:
            continue
        
        results = search(query, vector_dir)
        
        if not results:
            print("No results found\n")
            continue
        
        print(f"\nFound {len(results)} results:\n")
        
        for i, result in enumerate(results, 1):
            match_type = result.get('match_type', 'semantic')
            similarity = result.get('similarity', 0)
            
            print(f"{'='*60}")
            print(f"[{i}] [{match_type}] [score: {similarity:.4f}]")
            print(f"Source: {result['source_file']}")
            print(f"Key: {result['key']}")
            print(f"\nContent:\n{result['text']}")
            print()
        
        print()

if __name__ == "__main__":
    if os.name == 'nt':
        vector_dir = r"c:\myself\solugen_v2\solu_agent\agent_mcg\knowledge\kiro_cli_format_json\vectors"
    else:
        vector_dir = "/mnt/c/myself/solugen_v2/solu_agent/agent_mcg/knowledge/kiro_cli_format_json/vectors"
    
    if not os.path.exists(vector_dir):
        print(f"Vector directory not found: {vector_dir}")
    else:
        interactive_search(vector_dir)
