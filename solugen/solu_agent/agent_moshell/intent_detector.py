"""LLM-based intent detection and metadata extraction for agent_moshell."""
import json
import re
import litellm
from common.logger import logger

# ── Intent detection ──────────────────────────────────────────────────────────

_INTENT_PROMPT = """You are an intent classifier for Ericsson RAN domain questions. Determine intent by understanding the full context of the question, not just keywords.

**sc_query** — Query SOLELY about a System Constant (SC)
- SC identifiers: PP/RC/RP/L + 1-4 digits (e.g. PP100, RC56, RP692), case-insensitive
- Pure digits used as SC IDs ONLY when combined with SC context keywords (e.g. "sc 123", "syscon 456")
- Keywords: system constant, syscon, WP number
- SC field keywords (only when combined with an SC identifier or SC context): default value, description, min/max range, takes effect, mapping, usage,modules,effective condition, parameter name (the technical name mapped to an SC, e.g. "csiRsDeltaPowerCtrlOffsets" is the parameter name of RP692)
- Only sc_query if the question asks for nothing else (no configuration, no MOM, no feature)
Examples: "what is PP100", "RP692 default value", "syscon RC56", "wpnumber for maxUeCap", "sc 123"

**license_query** — Query SOLELY about License
- CXC + exactly 7 digits (e.g. CXC4012345) — always license_query
- License is the on/off switch for a feature, identified by a CXC number
- Keywords: license, FeatureKey, FeatureName, feature key, feature name, feature activation, how to activate/enable a feature
- Only license_query if the question is specifically about license identity or activation — NOT about feature description, dependencies, or principles
- Only license_query if the question asks for nothing else (no configuration, no MOM)
Examples: "what is the license for CA", "CXC4012345 feature name", "FeatureKey for Carrier Aggregation", "how to activate CA license"

**chitchat** — Greetings or questions completely unrelated to Ericsson RAN / moshell
- Greetings: hi, hello, hey, 你好, 早上好
- Questions about agent capabilities: what can you do, who are you, 你能做什么
- Completely off-topic questions with no RAN/moshell relevance
- NOT chitchat: anything containing FAJ numbers, CXC numbers, SC identifiers, MO names, or any Ericsson technical terms
Examples: "hi", "hello", "what can you do", "who are you", "你好", "你能做什么"

**general** — Everything else, including compound questions
- MOM/attribute queries, configuration, commands, troubleshooting
- Feature-related queries that are NOT about license: feature description, overview, dependencies, principles, parameters, FAJ identity numbers (e.g. "what is FAJ 121 4242", "what does CA do", "dependencies of MIMO")
- If the question spans multiple intent categories, classify as general
Examples: "how to configure CA", "attributes of AIRan", "CA license and configuration parameters", "what is FAJ 121 4242", "what are the dependencies of Carrier Aggregation"

Output ONLY one word: sc_query, license_query, chitchat, or general

Question: {question}
"""


def detect_intent(question: str) -> str:
    """Detect intent from question. Returns sc_query, license_query, or general."""
    try:
        response = litellm.completion(
            model="EricAI/tag:fast",
            messages=[{"role": "user", "content": _INTENT_PROMPT.format(question=question)}],
            temperature=0,
            timeout=30,
        )
        text = response.choices[0].message.content.strip().lower()
        # Extract just the intent label
        for intent in ("sc_query", "license_query", "chitchat", "general"):
            if intent in text:
                return intent
    except Exception as e:
        logger.warning(f"[IntentDetector] detect_intent failed: {e}, fallback to general")
    return "general"


# ── Metadata extraction ───────────────────────────────────────────────────────

_METADATA_PROMPT = """You are a metadata extractor for Ericsson RAN domain questions.
The intent has already been determined as: {intent}

Extract identifiers from the question:

For sc_query: extract SC identifiers (PP/RC/RP/L + digits, uppercase). e.g. ["PP100"]
For license_query: extract CXC numbers (CXCxxxxxxx) and feature names (any technology/feature name mentioned). e.g. cxcs:["CXC4012345"], feature_names:["Carrier Aggregation"]
For general: extract ALL of the following that are present:
  - sc_ids: SC identifiers (PP/RC/RP/L + digits)
  - cxcs: CXC numbers
  - feature_names: Complete feature names mentioned (e.g. "Carrier Aggregation", "256-QAM Uplink", "MIMO"). Must be a meaningful feature name — do NOT extract standalone generic words like "Uplink", "Downlink", "NR", "LTE", "feature", "license". Also include FAJ identity numbers (e.g. "FAJ 121 4242").
  - mo_terms: CamelCase or underscore MOM identifiers (AIRan, NRCellDU, gtpuEchoDscp) — exclude common words and field names like FeatureName, FeatureKey, parameterName

Output strict JSON only, no explanation:
{{"sc_ids":[],"cxcs":[],"feature_names":[],"mo_terms":[]}}

Question: {question}
"""

_EMPTY_METADATA = {"sc_ids": [], "cxcs": [], "feature_names": [], "mo_terms": []}


def extract_metadata(question: str, intent: str) -> dict:
    """Extract metadata from an already-rewritten sub-query."""
    try:
        response = litellm.completion(
            model="EricAI/tag:fast",
            messages=[{"role": "user", "content": _METADATA_PROMPT.format(intent=intent, question=question)}],
            temperature=0,
            timeout=30,
        )
        text = response.choices[0].message.content.strip()
        match = re.search(r'\{.*\}', text, re.DOTALL)
        if match:
            result = json.loads(match.group())
            for field in ("sc_ids", "cxcs", "feature_names", "mo_terms"):
                if not isinstance(result.get(field), list):
                    result[field] = []
            return result
    except Exception as e:
        logger.warning(f"[IntentDetector] extract_metadata failed: {e}")
    return dict(_EMPTY_METADATA)
