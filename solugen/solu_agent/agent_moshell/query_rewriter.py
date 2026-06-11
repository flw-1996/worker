"""Query rewriter: expand abbreviations (dict-only), resolve references, decompose compound queries."""
import re
import litellm
from common.logger import logger
from agent_moshell.telecom_abbr import TELECOM_ABBR

_REWRITE_PROMPT = """You are an Ericsson RAN domain expert. The abbreviations in the question have already been expanded. Your job:

1. Using the conversation history, replace ONLY pronouns and references ("it", "that", "this feature", "the parameter") with the specific technical term from history. Do NOT rephrase, rename, or reinterpret any other words.

2. Based on intent "{intent}", split if needed:
   - "sc_query" or "license_query": output one single question, do NOT split
   - "general": if the question contains two or more clearly independent sub-tasks, split into one sub-question per line
     Rules for splitting:
     * Each sub-question MUST include the original subject/identifier from the question (e.g. if question mentions "PP100", every sub-question about PP100 must say "PP100", not a paraphrase)
     * Do NOT invent or infer new subjects — only use what is explicitly in the question
     * When in doubt, split
     * Examples of compound questions that MUST be split:
       - "X的license和配置参数" → "X license" / "X configuration attributes"
       - "CXC1234567的feature name和对应的MOM参数" → "CXC1234567 feature name" / "CXC1234567 corresponding MOM attributes"
       - "X value and how to modify via moshell" → "X value" / "how to modify X via moshell"

IMPORTANT: Never rename, paraphrase, or substitute technical identifiers (PP100, CXC4012345, AIRan, etc.)

Conversation history:
{chat_history}

Question: {question}

Output: one sub-question per line, no numbering, no explanation.
"""


# Terms that should NOT be expanded even if present in TELECOM_ABBR
_NO_EXPAND = {"MOM", "SC", "SA", "DC", "TO", "PM"}  # domain-specific terms or too short/ambiguous


def _expand_abbrs(text: str) -> str:
    """Replace abbreviations found in TELECOM_ABBR using word-boundary matching.
    Only replaces standalone words. Never expands terms in _NO_EXPAND.
    """
    for abbr, expansion in sorted(TELECOM_ABBR.items(), key=lambda x: -len(x[0])):
        if abbr.upper() in _NO_EXPAND:
            continue
        pattern = r'(?<![A-Za-z0-9_])' + re.escape(abbr) + r'(?![A-Za-z0-9_])'
        if re.search(pattern, text, re.IGNORECASE):
            text = re.sub(pattern, expansion, text, flags=re.IGNORECASE)
    return text


def rewrite(question: str, chat_history: list, llm_model: str, intent: str = "general") -> list[str]:
    """Return a list of rewritten sub-queries (at least one). Falls back to [question] on error."""
    # Step 1: Dictionary-based abbreviation expansion (no LLM)
    expanded = _expand_abbrs(question)

    history_text = "\n".join(
        f"{m['role']}: {m['content']}" if isinstance(m, dict) and 'role' in m
        else (f"Human: {m['human']}" if isinstance(m, dict) and 'human' in m
              else (f"AI: {m['ai']}" if isinstance(m, dict) and 'ai' in m else str(m)))
        for m in (chat_history or [])[-4:]
    ) or "None"

    # Step 2: LLM for reference resolution + splitting
    prompt = _REWRITE_PROMPT.format(
        chat_history=history_text,
        question=expanded,
        intent=intent,
    )

    try:
        response = litellm.completion(
            model=f"EricAI/{llm_model}",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            timeout=30,
        )
        text = response.choices[0].message.content.strip()
        print(f"[QueryRewriter DEBUG] raw={repr(text)}")
        queries = [q.strip() for q in text.split('\n') if q.strip()]
        if queries:
            print(f"[QueryRewriter] {question!r} -> {queries}")
            return queries
    except Exception as e:
        logger.warning(f"[QueryRewriter] failed: {e}, using expanded question")
    return [expanded]
