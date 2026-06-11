#!/usr/bin/env python3
"""
Script to start vector store service
"""

import os
import sys
import argparse
import uvicorn

# Add paths
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

def main():
    parser = argparse.ArgumentParser(description="Start vector store HTTP service")
    parser.add_argument("--host", default="0.0.0.0", help="Service host address")
    parser.add_argument("--port", type=int, default=8009, help="Service port")
    parser.add_argument("--workers", type=int, default=1, help="Number of worker processes")
    parser.add_argument("--threads", type=int, default=1, help="Number of threads per worker")
    
    args = parser.parse_args()
    
    print(f"Starting vector store service...")
    print(f"Address: http://{args.host}:{args.port}")
    print(f"Workers: {args.workers}")
    print(f"Threads: {args.threads}")
    
    uvicorn.run(
        "vector_service:app",
        host=args.host,
        port=args.port,
        workers=args.workers,
        reload=False,
        loop="asyncio",
        http="h11",
        access_log=True
    )

if __name__ == "__main__":
    main()