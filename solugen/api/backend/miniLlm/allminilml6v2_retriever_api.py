from fastapi import APIRouter
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import os
import glob
import json
import numpy as np
import re
import sys
import asyncio
from concurrent.futures import ThreadPoolExecutor
from backend.settings import solu_gen_controller_settings

router = APIRouter()

model_path = os.path.join(os.path.dirname(__file__), 'all-MiniLM-L6-v2')

try:
    embedding_model = SentenceTransformer(model_path)
    if solu_gen_controller_settings.debug_print:
        print(f"[ALLMINILML6V2] ✓ Model loaded from {model_path}")
except:
    try:
        if solu_gen_controller_settings.debug_print:
            print("[ALLMINILML6V2] Model not found locally, downloading...")
        from .download_model import download_model
        download_model()
        embedding_model = SentenceTransformer(model_path)
        if solu_gen_controller_settings.debug_print:
            print("[ALLMINILML6V2] ✓ Model loaded successfully")
    except Exception as e:
        if solu_gen_controller_settings.debug_print:
            print(f"[ALLMINILML6V2] ✗ Failed to load model: {e}")
            print("[ALLMINILML6V2] Please run: python3 api/backend/miniLlm/download_model.py")
        sys.exit(1)

knowledge_base_cache = {}

def load_knowledge_base(vector_dir: str):
    if vector_dir in knowledge_base_cache:
        return knowledge_base_cache[vector_dir]
    
    knowledge_base = []
    if not os.path.exists(vector_dir):
        return knowledge_base
    
    vector_files = []
    for root, dirs, files in os.walk(vector_dir):
        for file in files:
            if file.endswith('_vectors.json'):
                vector_files.append(os.path.join(root, file))
    
    for vf in vector_files:
        try:
            with open(vf, 'r', encoding='utf-8') as f:
                data = json.load(f)
                for item in data['items']:
                    item['source_file'] = data['source_file']
                    knowledge_base.append(item)
        except:
            continue
    knowledge_base_cache[vector_dir] = knowledge_base
    return knowledge_base

class BatchConvertRequest(BaseModel):
    json_dir: str
    output_dir: str

class SearchRequest(BaseModel):
    query: str
    top_k: int = 10
    vector_dir: str
    similarity_threshold: float = 0.0
    exact_match_boost: float = 0.1
    return_scores: bool = True
    chunk_top_k: int = 5
    max_chunks: int = 10
    special_files: list = []  # 二维list: [["file1.json", "file2.json"], ["file3.json"]]
    special_top_k: int = 3
    special_threshold: float = 0.0

@router.post("/allminilml6v2_embed_batch")
def embed_batch(request: BatchConvertRequest):
    json_dir = request.json_dir
    output_dir = request.output_dir
    
    if not os.path.exists(json_dir):
        return {"error": f"JSON directory does not exist: {json_dir}"}
    
    os.makedirs(output_dir, exist_ok=True)
    
    json_files = []
    for root, dirs, files in os.walk(json_dir):
        if 'vectors' in root:
            continue
        for file in files:
            if file.endswith('.json'):
                json_files.append(os.path.join(root, file))
    
    if not json_files:
        return {"error": "No JSON files found", "json_dir": json_dir}
    
    source_count = len(json_files)
    processed_files = []
    failed_files = []
    total_items = 0
    
    print(f"\n[VECTOR CONVERSION START]", flush=True)
    print(f"  Source: {json_dir}", flush=True)
    print(f"  Output: {output_dir}", flush=True)
    print(f"  Source JSON files: {source_count}", flush=True)
    
    for json_file in json_files:
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            items = []
            for key, value in data.items():
                text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
                vector = embedding_model.encode(text).tolist()
                items.append({"key": key, "text": text, "vector": vector})
            
            rel_path = os.path.relpath(json_file, json_dir)
            base_name = os.path.splitext(os.path.basename(json_file))[0]
            
            # 保持目录结构
            rel_dir = os.path.dirname(rel_path)
            if rel_dir:
                vector_subdir = os.path.join(output_dir, rel_dir)
                os.makedirs(vector_subdir, exist_ok=True)
                output_file = os.path.join(vector_subdir, f"{base_name}_vectors.json")
            else:
                output_file = os.path.join(output_dir, f"{base_name}_vectors.json")
            
            output_data = {
                "source_file": rel_path,
                "total_items": len(items),
                "items": items
            }
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(output_data, f, ensure_ascii=False, indent=2)
            
            processed_files.append(rel_path)
            total_items += len(items)
        except Exception as e:
            failed_files.append({"file": os.path.relpath(json_file, json_dir), "error": str(e)})
            continue
    
    vector_files = []
    for root, dirs, files in os.walk(output_dir):
        for file in files:
            if file.endswith('_vectors.json'):
                vector_files.append(os.path.join(root, file))
    
    destination_count = len(vector_files)
    
    conversion_status = "success" if source_count == destination_count else "warning"
    missing_count = source_count - destination_count
    
    print(f"\n[VECTOR CONVERSION SUMMARY]", flush=True)
    print(f"  Status: {conversion_status.upper()}", flush=True)
    print(f"  Source JSON: {source_count}", flush=True)
    print(f"  Destination vectors: {destination_count}", flush=True)
    print(f"  Processed: {len(processed_files)}", flush=True)
    print(f"  Failed: {len(failed_files)}", flush=True)
    print(f"  Total items: {total_items}", flush=True)
    if missing_count > 0:
        print(f"  ⚠️  WARNING: Missing {missing_count} files!", flush=True)
    if failed_files:
        print(f"  Failed files: {[f['file'] for f in failed_files[:3]]}", flush=True)
    if conversion_status == 'success':
        print(f"  ✅ All converted successfully!", flush=True)
    print(f"[VECTOR CONVERSION END]\n", flush=True)
    
    result = {
        "status": conversion_status,
        "json_dir": json_dir,
        "output_dir": output_dir,
        "source_json_count": source_count,
        "destination_vector_count": destination_count,
        "processed_files": len(processed_files),
        "failed_files": len(failed_files),
        "total_items": total_items,
        "files": processed_files
    }
    
    if missing_count > 0:
        result["warning"] = f"Missing {missing_count} vector files. Some conversions may have failed."
    
    if failed_files:
        result["failed_details"] = failed_files
    
    return result

def chunk_long_query(query: str, max_words: int = 10, max_chunks: int = 10, overlap: bool = True):
    has_chinese = bool(re.search(r'[\u4e00-\u9fa5]', query))
    has_english = bool(re.search(r'[a-zA-Z]', query))
    
    if has_chinese and has_english:

        segments = []
        current_segment = ""
        is_chinese_segment = False
        
        for char in query:
            if '\u4e00' <= char <= '\u9fa5':  # Chinese character
                if current_segment and not is_chinese_segment:
                    segments.append((current_segment.strip(), 'english'))
                    current_segment = ""
                current_segment += char
                is_chinese_segment = True
            else:  # Non-Chinese
                if current_segment and is_chinese_segment:
                    segments.append((current_segment, 'chinese'))
                    current_segment = ""
                current_segment += char
                is_chinese_segment = False
        
        if current_segment:
            if is_chinese_segment:
                segments.append((current_segment, 'chinese'))
            else:
                segments.append((current_segment.strip(), 'english'))
        
        all_chunks = []
        for segment_text, segment_type in segments:
            if not segment_text:
                continue
            
            if segment_type == 'chinese':
                for i in range(0, len(segment_text), 5):
                    if len(all_chunks) >= max_chunks:
                        break
                    chunk = segment_text[i:i+5]
                    if chunk:
                        all_chunks.append(chunk)
            else:
                words = segment_text.split()
                if len(words) > max_words:
                    if overlap:
                        step = int(max_words * 0.9)
                        for i in range(0, len(words) - max_words + 1, step):
                            if len(all_chunks) >= max_chunks:
                                break
                            all_chunks.append(' '.join(words[i:i + max_words]))
                    else:
                        num_splits = min(max_chunks - len(all_chunks), (len(words) + max_words - 1) // max_words)
                        chunk_size = len(words) // num_splits
                        for i in range(num_splits):
                            start = i * chunk_size
                            end = start + chunk_size if i < num_splits - 1 else len(words)
                            all_chunks.append(' '.join(words[start:end]))
                else:
                    all_chunks.append(segment_text)
        
        return all_chunks[:max_chunks] if all_chunks else []
    else:
        if has_chinese:
            chunks = []
            for i in range(0, len(query), 5):
                if len(chunks) >= max_chunks:
                    break
                chunk = query[i:i+5]
                if chunk.strip():
                    chunks.append(chunk)
            return chunks
        else:
            words = query.split()
            if len(words) <= max_words:
                return []
            
            chunks = []
            
            if overlap:
                step = int(max_words * 0.9)  # 90% step = 10% overlap
                for i in range(0, len(words) - max_words + 1, step):
                    if len(chunks) >= max_chunks:
                        break
                    chunks.append(' '.join(words[i:i + max_words]))
            else:
                num_splits = min(max_chunks, (len(words) + max_words - 1) // max_words)
                chunk_size = len(words) // num_splits
                for i in range(num_splits):
                    start = i * chunk_size
                    end = start + chunk_size if i < num_splits - 1 else len(words)
                    chunks.append(' '.join(words[start:end]))
            
            return chunks

def search_in_common_pool(knowledge_base, query_vectors, query_chunks, similarity_threshold, return_scores):
    chunk_results = [[] for _ in query_chunks]
    common_results = []
    
    for item in knowledge_base:
        vec2 = np.array(item['vector'])
        similarities = []
        
        for idx, qv in enumerate(query_vectors):
            vec1 = np.array(qv)
            sim = float(np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2)))
            similarities.append(sim)
            
            if sim >= similarity_threshold:
                chunk_results[idx].append({
                    "key": item['key'],
                    "text": item['text'],
                    "source_file": item['source_file'],
                    "similarity": sim
                })
        
        if not similarities:
            continue
        max_sim = max(similarities)
        if max_sim >= similarity_threshold:
            result = {
                "key": item['key'],
                "text": item['text'],
                "source_file": item['source_file'],
                "match_type": "semantic"
            }
            if return_scores:
                result["similarity"] = max_sim
                if len(query_chunks) > 1:
                    result["matched_chunk"] = similarities.index(max_sim)
            common_results.append(result)
    
    for chunk_res in chunk_results:
        chunk_res.sort(key=lambda x: x['similarity'], reverse=True)
    
    return common_results, chunk_results

def search_in_special_pool(special_docs, query_vectors, query_chunks, similarity_threshold, return_scores):
    chunk_special_results = [[] for _ in query_chunks]
    special_results = []
    
    for item in special_docs:
        vec2 = np.array(item['vector'])
        similarities = []
        
        for idx, qv in enumerate(query_vectors):
            vec1 = np.array(qv)
            sim = float(np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2)))
            similarities.append(sim)
            
            if sim >= similarity_threshold:
                chunk_special_results[idx].append({
                    "key": item['key'],
                    "text": item['text'],
                    "source_file": item['source_file'],
                    "similarity": sim,
                    "match_type": "special_chunk"
                })
        
        if not similarities:
            continue
        max_sim = max(similarities)
        if max_sim >= similarity_threshold:
            result = {
                "key": item['key'],
                "text": item['text'],
                "source_file": item['source_file'],
                "match_type": "special_semantic"
            }
            if return_scores:
                result["similarity"] = max_sim
            special_results.append(result)
    
    for chunk_res in chunk_special_results:
        chunk_res.sort(key=lambda x: x['similarity'], reverse=True)
    
    special_results.sort(key=lambda x: x.get('similarity', 0), reverse=True)
    
    return special_results, chunk_special_results

@router.post("/semantic_search_allminilml6v2")
async def semantic_search(request: SearchRequest):
    query = request.query
    top_k = request.top_k
    chunk_top_k = request.chunk_top_k
    special_top_k = request.special_top_k
    vector_dir = request.vector_dir
    similarity_threshold = request.similarity_threshold
    special_threshold = request.special_threshold
    exact_match_boost = request.exact_match_boost
    return_scores = request.return_scores
    
    all_docs = load_knowledge_base(vector_dir)
    if not all_docs:
        return {
            "query": query,
            "error": "Knowledge base is empty",
            "vector_dir": vector_dir,
            "results": []
        }
    
    # 扁平化 special_files（二维列表）并支持目录匹配
    flat_special_files = [f for group in request.special_files for f in group]
    special_files_set = set()
    
    for item in flat_special_files:
        if not item.endswith('.json'):
            for doc in all_docs:
                source_file = doc['source_file']
                dir_prefix = item if item.endswith('/') else item + '/'
                if source_file.startswith(dir_prefix) or source_file.startswith(item.replace('/', os.sep)):
                    special_files_set.add(source_file)
        else:
            special_files_set.add(item)
    
    special_docs = [doc for doc in all_docs if doc['source_file'] in special_files_set]
    knowledge_base = [doc for doc in all_docs if doc['source_file'] not in special_files_set]
    
    cxc_codes = re.findall(r'CXC\d{7}', query.upper())
    rp_codes = re.findall(r'RP\d{3,4}', query.upper())
    faj_codes = re.findall(r'FAJ\d{7}', query.upper())
    cn_keywords = re.findall(r'[\u4e00-\u9fa5]{2,}', query)
    en_keywords = re.findall(r'\b[A-Za-z]{3,}\b', query)
    all_keywords = cxc_codes + rp_codes + faj_codes + cn_keywords + en_keywords
    
    exact_matches = []
    partial_matches = []
    
    for item in all_docs:
        text_upper = item['text'].upper()
        match_score = 0
        match_type = None
        
        for code in cxc_codes + faj_codes:
            if code in text_upper:
                match_score = 1.0 + exact_match_boost
                match_type = "code_exact"
                break
        
        if not match_type and all_keywords:
            matched_count = sum(1 for kw in all_keywords if kw.upper() in text_upper)
            if matched_count > 0:
                match_score = 0.8 + (matched_count / len(all_keywords)) * 0.2
                match_type = "multi_keyword"
        
        if not match_type:
            query_words = query.lower().split()
            matched = sum(1 for word in query_words if len(word) > 2 and word in item['text'].lower())
            if matched > 0:
                match_score = 0.6 + (matched / len(query_words)) * 0.2
                match_type = "partial"
        
        if match_type:
            result = {
                "key": item['key'],
                "text": item['text'],
                "source_file": item['source_file'],
                "match_type": match_type
            }
            if return_scores:
                result["similarity"] = match_score
            
            if match_type == "code_exact":
                exact_matches.append(result)
            else:
                partial_matches.append(result)
    
    keyword_matches = exact_matches + partial_matches
    keyword_matches.sort(key=lambda x: x.get('similarity', 0), reverse=True)
    keyword_top_results = keyword_matches[:top_k]
    
    query_chunks = chunk_long_query(query, max_words=10, max_chunks=request.max_chunks)
    num_chunks = len(query_chunks)
    
    # Print chunk information
    if solu_gen_controller_settings.debug_print:
        print(f"\n[QUERY CHUNKING]")
        print(f"  Original query: {query}")
        print(f"  Total chunks: {num_chunks}")
        if query_chunks:
            for i, chunk in enumerate(query_chunks):
                print(f"  Chunk {i}: {chunk}")
        else:
            print(f"  (No chunking - query too short)")
        print()
    
    # Always encode the whole query for whole question retrieval
    query_vector_whole = embedding_model.encode(query)
    
    # 并行检索
    worker_chunk_stats = []
    if query_chunks:
        # If we have chunks, encode them
        query_vectors = [embedding_model.encode(q) for q in query_chunks]
    else:
        # If no chunks, use whole query as single "chunk" for processing
        query_vectors = [query_vector_whole]
        query_chunks = [query]  # Treat whole query as single chunk
        num_chunks = 1
    
    query_vectors_for_search = query_vectors
    query_chunks_for_search = query_chunks
    
    MAX_WORKERS = 6

    special_groups = []
    for group in request.special_files:
        group_docs = []
        for item in group:
            if not item.endswith('.json'):
                # 目录匹配
                dir_prefix = item if item.endswith('/') else item + '/'
                for doc in special_docs:
                    source_file = doc['source_file']
                    if source_file.startswith(dir_prefix) or source_file.startswith(item.replace('/', os.sep)):
                        if doc not in group_docs:
                            group_docs.append(doc)
            else:
                # 文件匹配
                for doc in special_docs:
                    if doc['source_file'] == item and doc not in group_docs:
                        group_docs.append(doc)
        if group_docs:
            special_groups.append(group_docs)
    
    max_workers = min(MAX_WORKERS, 1 + len(special_groups))
    
    loop = asyncio.get_event_loop()
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = []
        
        # common pool 任务
        futures.append(('common', loop.run_in_executor(
            executor, search_in_common_pool, 
            knowledge_base, query_vectors_for_search, query_chunks_for_search, similarity_threshold, return_scores
        )))
        
        # 每个 special group 一个任务
        for idx, docs in enumerate(special_groups):
            futures.append((f'special_worker_{idx}', loop.run_in_executor(
                executor, search_in_special_pool,
                docs, query_vectors_for_search, query_chunks_for_search, special_threshold, return_scores
            )))
        
        common_results, chunk_results = await futures[0][1]
        special_results, chunk_special_results = [], [[] for _ in query_chunks_for_search]
        worker_stats = []
        worker_whole_results = []
        worker_chunk_results = []
        special_workers_whole = []
        special_workers_chunk = []
        
        # Calculate per_chunk_limit early for use in worker loop
        total_chunk_results = sum(len(c) for c in chunk_results)
        chunk_budget = chunk_top_k * 5
        if total_chunk_results <= chunk_budget:
            per_chunk_limit = chunk_top_k
        else:
            per_chunk_limit = max(3, chunk_budget // len(query_chunks_for_search)) if len(query_chunks_for_search) > 0 else 0
        
        for i in range(1, len(futures)):
            worker_name = futures[i][0]
            sr, csr = await futures[i][1]
            sr_sorted = sorted(sr, key=lambda x: x.get('similarity', 0), reverse=True)
            worker_whole_results.append((worker_name, len(sr_sorted[:special_top_k]), len(sr_sorted)))
            worker_stats.append((worker_name, len(sr), sum(len(c) for c in csr)))
            worker_chunk_results.append((worker_name, csr))
            worker_chunk_stats.append((worker_name, [len(c) for c in csr]))
            
            special_workers_whole.append((worker_name, sr_sorted[:special_top_k]))
            
            # Store each chunk separately for this worker
            for chunk_idx, chunk_res in enumerate(csr):
                special_workers_chunk.append((f"{worker_name}_chunk{chunk_idx}", chunk_res[:per_chunk_limit]))
            
            special_results.extend(sr_sorted[:special_top_k])
    
    common_results.sort(key=lambda x: x.get('similarity', 0), reverse=True)
    
    whole_common_top_results = common_results[:top_k]
    whole_special_top_results = special_results
    
    # Determine if we had real chunks (not just whole query treated as chunk)
    had_real_chunks = len(chunk_long_query(query, max_words=10, max_chunks=request.max_chunks)) > 0
    
    if had_real_chunks:
        total_chunk_results = sum(len(c) for c in chunk_results)
        if 'worker_chunk_results' in locals():
            for worker_name, csr in worker_chunk_results:
                total_chunk_results += sum(len(c) for c in csr)
        
        chunk_budget = chunk_top_k * 5
        if total_chunk_results <= chunk_budget:
            per_chunk_limit = chunk_top_k
        else:
            per_chunk_limit = max(3, chunk_budget // len(query_chunks_for_search))
    else:
        per_chunk_limit = 0
        # Don't include chunk results if we didn't have real chunks
        chunk_results = []
        if 'worker_chunk_results' in locals():
            worker_chunk_results = []
    
    chunk_common_top_results = []
    chunk_special_top_results = []
    if had_real_chunks:
        for chunk_res in chunk_results:
            chunk_common_top_results.extend(chunk_res[:per_chunk_limit])
        if 'worker_chunk_results' in locals():
            for worker_name, csr in worker_chunk_results:
                for chunk_res in csr:
                    chunk_special_top_results.extend(chunk_res[:per_chunk_limit])
    
    all_results = keyword_top_results + whole_common_top_results + whole_special_top_results + chunk_common_top_results + chunk_special_top_results
    before_dedup_count = len(all_results)
    
    seen_keys = {}
    for result in all_results:
        unique_key = (result['source_file'], result['key'])
        if unique_key not in seen_keys or result.get('similarity', 0) > seen_keys[unique_key].get('similarity', 0):
            seen_keys[unique_key] = result
    
    final_results = list(seen_keys.values())
    final_results.sort(key=lambda x: x.get('similarity', 0), reverse=True)
    
    returned_results = final_results
    
    # 计算符合阈值的总数
    threshold_matched = len(common_results) + len(special_results) + len(keyword_matches)
    # 计算worker筛选后的总数
    after_topk = len(keyword_top_results) + len(whole_common_top_results) + len(whole_special_top_results) + len(chunk_common_top_results) + len(chunk_special_top_results)
    
    if solu_gen_controller_settings.debug_print:
        print(f"\n[RETRIEVAL SUMMARY]\n")
        print(f"  Keyword Matching:")
        print(f"    Results: {len(keyword_top_results)}/{len(keyword_matches)} (after topK / total matched)")
        print(f"\n  Whole Question:")
        print(f"    Common:")
        print(f"      common_worker_0: {len(whole_common_top_results)}/{len(common_results)}")
        for idx, res in enumerate(whole_common_top_results, 1):
            print(f"        {idx}. [{res.get('source_file', 'N/A')}] {res.get('key', 'N/A')} (sim: {res.get('similarity', 'N/A')})")
        if 'worker_whole_results' in locals() and worker_whole_results:
            print(f"    Special:")
            for worker_idx, (worker_name, top_count, total_count) in enumerate(worker_whole_results):
                print(f"      {worker_name}: {top_count}/{total_count}")
                if 'special_workers_whole' in locals() and worker_idx < len(special_workers_whole):
                    worker_results = special_workers_whole[worker_idx][1]
                    for idx, res in enumerate(worker_results, 1):
                        print(f"        {idx}. [{res.get('source_file', 'N/A')}] {res.get('key', 'N/A')} (sim: {res.get('similarity', 'N/A')})")
        elif whole_special_top_results:
            print(f"    Special: {len(whole_special_top_results)}/{len(special_results) if special_results else 0}")
            for idx, res in enumerate(whole_special_top_results, 1):
                print(f"      {idx}. [{res.get('source_file', 'N/A')}] {res.get('key', 'N/A')} (sim: {res.get('similarity', 'N/A')})")
        if had_real_chunks:
            print(f"\n  Chunks Retrieval:")
            print(f"    Common:")
            print(f"      common_worker_0:")
            for i, chunk_res in enumerate(chunk_results):
                topk_results = chunk_res[:per_chunk_limit]
                print(f"        Chunk{i}: {len(topk_results)}/{len(chunk_res)}")
                for idx, res in enumerate(topk_results, 1):
                    print(f"          {idx}. [{res.get('source_file', 'N/A')}] {res.get('key', 'N/A')} (sim: {res.get('similarity', 'N/A')})")
            print(f"    Special:")
            if worker_chunk_stats:
                for worker_idx, (worker_name, chunk_counts) in enumerate(worker_chunk_stats):
                    print(f"      {worker_name}:")
                    for i, count in enumerate(chunk_counts):
                        topk_count = min(per_chunk_limit, count)
                        print(f"        Chunk{i}: {topk_count}/{count}")
                        if worker_idx < len(worker_chunk_results):
                            chunk_res = worker_chunk_results[worker_idx][1][i][:per_chunk_limit]
                            for idx, res in enumerate(chunk_res, 1):
                                print(f"          {idx}. [{res.get('source_file', 'N/A')}] {res.get('key', 'N/A')} (sim: {res.get('similarity', 'N/A')})")
            else:
                for i, chunk_res in enumerate(chunk_special_results):
                    topk_results = chunk_res[:per_chunk_limit]
                    print(f"      Chunk{i}: {len(topk_results)}/{len(chunk_res)}")
                    for idx, res in enumerate(topk_results, 1):
                        print(f"        {idx}. [{res.get('source_file', 'N/A')}] {res.get('key', 'N/A')} (sim: {res.get('similarity', 'N/A')})")
        else:
            print(f"\n  Chunks Retrieval:")
            print(f"    (Query too short, no chunks generated - only whole question retrieval performed)")
        
        print(f"\n  Workers (raw retrieval results):")
        num_special_groups = len(special_groups) if 'special_groups' in locals() else 0
        total_workers = 1 + num_special_groups  # Always 1 common worker + special workers
        print(f"    Total: {total_workers} workers (1 common + {num_special_groups} special groups)")
        chunk_count_display = sum(len(c) for c in chunk_results) if had_real_chunks and chunk_results else 0
        chunk_topk_display = len(chunk_common_top_results) if had_real_chunks else 0
        print(f"    └─ common_worker_0: whole={len(common_results)}, chunks={chunk_count_display} | after topK: whole={len(whole_common_top_results)}, chunks={chunk_topk_display}")
        if 'worker_stats' in locals():
            for idx, (worker_name, whole_count, chunk_count) in enumerate(worker_stats):
                # 计算该worker的topK后结果
                worker_whole_topk = worker_whole_results[idx][1] if idx < len(worker_whole_results) else 0
                # 计算该worker的chunk topK后结果
                if had_real_chunks:
                    worker_chunk_topk = sum(min(per_chunk_limit, len(c)) for c in worker_chunk_results[idx][1]) if idx < len(worker_chunk_results) else 0
                else:
                    chunk_count = 0
                    worker_chunk_topk = 0
                print(f"    └─ {worker_name}: whole={whole_count}, chunks={chunk_count} | after topK: whole={worker_whole_topk}, chunks={worker_chunk_topk}")
        
        print(f"\n  Pipeline (filtering process):")
        print(f"    All templates: {len(all_docs)}")
        print(f"    → Threshold matched: {threshold_matched}")
        print(f"    → After worker topK: {after_topk} (includes {len(keyword_top_results)} keyword results)")
        print(f"    → After deduplication: {len(final_results)}")
    
    # Return categorized results for token optimization
    categorized_results = {
        "keyword": keyword_top_results,
        "whole_common_worker_0": whole_common_top_results
    }
    
    # Add individual special worker results
    if 'special_workers_whole' in locals():
        for worker_name, worker_results in special_workers_whole:
            categorized_results[f"whole_{worker_name}"] = worker_results
    
    if 'special_workers_chunk' in locals():
        for chunk_name, chunk_results_list in special_workers_chunk:
            categorized_results[chunk_name] = chunk_results_list
    
    # Also add common chunks separately (only if we had real chunks)
    if had_real_chunks and chunk_results:
        for chunk_idx, chunk_res in enumerate(chunk_results):
            categorized_results[f"common_worker_0_chunk{chunk_idx}"] = chunk_res[:per_chunk_limit]
    
    return {"results": returned_results, "categorized": categorized_results}
