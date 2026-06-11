from fastapi import APIRouter
from pydantic import BaseModel
import re
import math
import json
import os
from pathlib import Path
from collections import Counter

router = APIRouter()

class BM25Retriever:
    def __init__(self, json_dir=None, k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b
        self.json_dir = json_dir
        self.all_templates = {}
        self.docs = {}
        self.avgdl = 0
        self.idf = {}
        
        if json_dir:
            self._initialize(json_dir)
    
    def _initialize(self, json_dir):
        self.json_dir = json_dir
        self.all_templates = self._load_json_templates(Path(json_dir))
        self.docs = self._build_docs()
        self.avgdl = sum(len(doc['tokens']) for doc in self.docs.values()) / len(self.docs) if self.docs else 0
        self.idf = self._calculate_idf()
    
    def _load_json_templates(self, json_dir):
        templates = {}
        self.key_source = {}  # key -> source filename
        if not json_dir.exists():
            return templates
        
        json_files = list(json_dir.glob('*.json'))
        
        for json_file in json_files:
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                for key, value in data.items():
                    if isinstance(value, dict):
                        for sub_key, content in value.items():
                            if isinstance(content, str):
                                composite_key = f"{key}_{sub_key}"
                                templates[composite_key] = content
                                self.key_source[composite_key] = json_file.name
                    elif isinstance(value, str):
                        templates[key] = value
                        self.key_source[key] = json_file.name
            except:
                continue
        
        return templates
    
    def _tokenize(self, text):
        text = text.lower()
        tokens = re.findall(r'[a-z]+|\d+|[\u4e00-\u9fff]+', text)
        cxc_codes = re.findall(r'cxc\d+', text)
        tokens.extend(cxc_codes)
        return tokens
    
    def _extract_comments(self, template):
        comments = []
        for line in template.split('\n'):
            if line.strip().startswith('#'):
                comment = line.strip().lstrip('#').strip()
                comment = comment.replace('function:', '').strip()
                if comment:
                    comments.append(comment)
        return ' '.join(comments)
    
    def _build_docs(self):
        docs = {}
        for key, template in self.all_templates.items():
            key_text = key.replace('_', ' ')
            comments = self._extract_comments(template)
            full_text = f"{key_text} {comments}"
            tokens = self._tokenize(full_text)
            docs[key] = {
                'text': full_text,
                'tokens': tokens,
                'tf': Counter(tokens)
            }
        return docs
    
    def _calculate_idf(self):
        N = len(self.docs)
        df = Counter()
        for doc in self.docs.values():
            for token in set(doc['tokens']):
                df[token] += 1
        
        idf = {}
        for token, freq in df.items():
            idf[token] = math.log((N - freq + 0.5) / (freq + 0.5) + 1)
        return idf
    
    def _bm25_score(self, query_tokens, doc_key):
        doc = self.docs[doc_key]
        score = 0
        
        for token in query_tokens:
            if token not in self.idf:
                continue
            
            tf = doc['tf'].get(token, 0)
            doc_len = len(doc['tokens'])

            if len(token) >= 8:
                boost = 20.0
            elif len(token) >= 6:
                boost = 5.0
            elif len(token) >= 4:
                boost = 2.0
            else:
                boost = 0.5
            
            numerator = tf * (self.k1 + 1)
            denominator = tf + self.k1 * (1 - self.b + self.b * (doc_len / self.avgdl))
            score += self.idf[token] * (numerator / denominator) * boost
        
        return score
    
    def search(self, user_query, top_k=10):
        query_tokens = self._tokenize(user_query)
        has_cxc_code = any(token.startswith('cxc') and len(token) >= 8 for token in query_tokens)
        
        scores = {}
        for key in self.all_templates.keys():
            score = self._bm25_score(query_tokens, key)
            if score > 0:
                scores[key] = score

        if has_cxc_code:
            cxc_code = next(token for token in query_tokens if token.startswith('cxc') and len(token) >= 8)
            filtered_scores = {k: v for k, v in scores.items() if cxc_code in self.docs[k]['text'].lower()}
            if filtered_scores:
                scores = filtered_scores
        
        top_results = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
        
        results = []
        for key, score in top_results:
            results.append({
                'template_key': key,
                'source_file': self.key_source.get(key, 'N/A'),
                'template_content': self.all_templates[key],
                'score': round(score, 4)
            })
        
        return results

retriever_cache = {}

class SearchRequest(BaseModel):
    query: str
    top_k: int = 15
    json_dir: str  # 必填参数

@router.post("/bm25_search")
def bm25_search(request: SearchRequest):

    json_dir = request.json_dir

    if json_dir in retriever_cache:
        retriever = retriever_cache[json_dir]
    else:
        retriever = BM25Retriever(json_dir=json_dir)
        retriever_cache[json_dir] = retriever
    
    results = retriever.search(request.query, top_k=request.top_k)
    
    return {
        "query": request.query,
        "algorithm": "BM25",
        "json_dir": json_dir,
        "top_k": request.top_k,
        "total_results": len(results),
        "results": results
    }
