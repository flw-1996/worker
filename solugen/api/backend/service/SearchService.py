import json
import os
import sys
import re
import requests
from typing import List, Optional, Dict, Tuple, Any

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.abspath(os.path.join(current_dir, ".."))
grandparent_dir = os.path.abspath(os.path.join(parent_dir, ".."))
grandgrandparent_dir = os.path.abspath(os.path.join(grandparent_dir, ".."))

for path in (current_dir, parent_dir, grandparent_dir, grandgrandparent_dir):
    if path not in sys.path:
        sys.path.append(path)

from sqlalchemy.orm import Session

from backend.common.cost_time_decorator import cost_time_without_pre_log
from backend.common.agent_config import get_backend_agent
from backend.entity.base.Log import log
from backend.service.BaseService import BaseService
from backend.settings import solu_gen_controller_settings
from backend.vo.search import ReqVo

class RequestError(Exception):
    """Custom exception class for database operation failures"""
    pass

def _add_session(manager, eid, title):
    insert_res = manager.execute_insert(
        """
        INSERT INTO t_session (title, eid, status, update_time)
        VALUES (:title, :eid, 1, NOW())
        """,
        {"title": title, "eid": eid}
    )

    if insert_res.success:
        session_id = insert_res.data['inserted_id']
        log.info(f"New session ID: {session_id}")
        return session_id

    raise Exception(f"Insert failed: {insert_res.error['message']}")

def _save_chat_history(
        db_manager,
        eid: str,
        session_id: int,
        question_context: str,
        question_prompt: str,
        answer: str,
        agent: str,
        step_responses: List[Dict],
) -> int:
    """Save chat history to database

    Args:
        eid: User ID
        session_id: Session ID
        question_context: Original question content
        question_prompt: Actual prompt sent
        answer: Answer content
        agent: Agent used

    Returns:
        int: Newly inserted chat history ID
    """
    insert_res = db_manager.execute_insert(
        """
        INSERT INTO t_session_chat_history
            (eid, session_id, question_context, question_prompt, answer_context, step_responses, agent)
        VALUES
            (:eid, :session_id, :question_context, :question_prompt, :answer_context, :step_responses, :agent)
        """,
        {
            "eid": eid,
            "session_id": session_id,
            "question_context": question_context,
            "question_prompt": question_prompt,
            "answer_context": answer,
            "agent": agent,
            "step_responses": json.dumps(step_responses),
        }
    )

    if insert_res.success:
        chat_history_id = insert_res.data['inserted_id']
        log.info(f"New chat ID: {chat_history_id}")
        return chat_history_id

    raise Exception(f"Failed to save chat history: {insert_res.error['message']}")

def _update_session_title(db_manager, session_id, question_context):
    update_res = db_manager.execute_update(
        "UPDATE t_session SET title = :title WHERE id = :session_id",
        [
            {
                "title": question_context, "session_id": session_id
            }
        ],
        batch_size=100
    )
    if not update_res.success:
        raise Exception(f"Failed to update session title: {update_res.error['message']}")

def _update_chat_history_status(db_manager, to_delete_chat_history_ids):
    update_res = db_manager.execute_update(
        """
        UPDATE t_session_chat_history SET status = :status WHERE id IN :id
        """,
        [
            {
                "status": 0, "id": to_delete_chat_history_ids
            }
        ],
        batch_size=100
    )
    if not update_res.success:
        raise Exception(f"Failed to update chat history status: {update_res.error['message']}")

def _format_history_item(item: Dict) -> List[Dict]:
    """Format single history item to conversation flow format"""
    formatted = []
    if 'question' in item:
        formatted.append({"type": "human", "human": item['question']})
    if item.get('answer'):
        formatted.append({"type": "ai", "ai": item['answer']})
    return formatted

def _get_recent_chat_history(chat_history: List[Dict], max_length: int = 10) -> List[Dict]:
    """Get recent chat history"""
    recent_history = [dict(item) for item in chat_history[-max_length:]]  # shallow copy each item
    if recent_history:
        recent_history[-1]['answer'] = None  # Ensure last question has no answer
    return recent_history

def _build_formatted_history(chat_history: List[Dict]) -> List[Dict]:
    """Build formatted history"""
    # return [_format_history_item(item) for item in chat_history]
    formatted_history = []
    for item in chat_history:
        formatted_history.extend(_format_history_item(item))
    return formatted_history

def _filter_empty_responses(formatted_history: List[Dict]) -> List[Dict]:
    """Filter out empty response history"""
    # return [item for item in formatted_history if item["outputs"]]
    filtered = []
    i = 0
    while i < len(formatted_history):
        if (
            formatted_history[i]["type"] == "human"
            and i + 1 < len(formatted_history)
            and formatted_history[i + 1]["type"] == "ai"
        ):
            ai_response = formatted_history[i + 1].get("ai", "").strip()
            if ai_response:  # Keep complete conversation pairs
                filtered.append(formatted_history[i])
                filtered.append(formatted_history[i + 1])
        i += 2  # Process one pair at a time
    return filtered

def _for_agent(question: str, agent: str = "mum") -> Dict[str, str]:
    """
    Check if the question is for a specific agent.
    """
    
    if agent and agent.startswith('@'):
            agent = agent[1:]
    agent_question = {"agent_type": agent}

    if question.startswith("@"):
        words = question.split(" ")
        agent_name = words[0][1:]
        agent_question["agent_type"] = agent_name
        agent_question["question"] = " ".join(words[1:])
    else:
        agent_question["question"] = question

    return agent_question

def _chat_request(
        llm: str,
        chat_history: List[Dict],
        agent: str = None,
        max_history_length: int = 10,
        mkr_mode: str = None,
) -> tuple[Any, str, Any, Any]:
    # Remove chat_history objects with status=0 from array
    chat_history = [item for item in chat_history if item.get("status") == 1]

    # Get and process recent history
    recent_history = _get_recent_chat_history(chat_history, max_history_length)
    formatted_history = _build_formatted_history(recent_history)
    filtered_history = _filter_empty_responses(formatted_history)

    # Question
    last_question = recent_history[-1]["question"] if recent_history else ""

    # Use provided agent, or extract from question if not provided
    if agent:
        agent_type = agent
    else:
        agent_question = _for_agent(last_question)
        agent_type = agent_question["agent_type"]

    # API call instead of direct web_user call
    try:
        api_payload = {
            "question": last_question,
            "agent": agent_type,
            "chat_history": filtered_history,
            "llm": llm
        }
        if mkr_mode:
            api_payload["mkr_mode"] = mkr_mode

        response = requests.post(
            solu_gen_controller_settings.chat_url,
            headers={"Content-Type": "application/json"},
            json=api_payload,
            timeout=9000
        )
        response.raise_for_status()
        api_response = response.json()

        answer = api_response.get("answer", "Please try again.")
        return last_question, answer, []

    except requests.exceptions.RequestException as e:
        log.error(f"API request failed: {e}")
        return last_question, "Service temporarily unavailable. Please try again.", []

def _find_chat_history(db_manager, session_id):
    query_res = db_manager.execute_query(
        """SELECT * FROM t_session_chat_history WHERE session_id = :session_id AND status = 1 ORDER BY create_time""",
        {"session_id": session_id}
    )
    if query_res.success:
        return query_res.data
    else:
        raise Exception(f"Query failed: {query_res.error['message']}")

def markdown_link_to_html(text):
    """
    Convert Markdown format links to HTML <a> tags

    Args:
        text (str): Original text containing Markdown links

    Returns:
        str: Converted text with all Markdown links as HTML format
    """
    # Match Markdown link format [link_text](url "title")
    pattern = r'\[(.*?)\]\((.*?)(?: "(.*?)")?\)'

    def replacement(match):
        link_text = match.group(1)
        url = match.group(2)
        title = match.group(3)

        a_tag = f'<a href="{url}" target="_blank" '
        if title:
            a_tag += f' title="{title}"'
        a_tag += f'>{link_text}</a>'
        return a_tag

    return re.sub(pattern, replacement, text)

def _format_chat_history(data):
    converted = []
    for item in data:
        item['step_responses'] = json.loads(item['step_responses']) if item['step_responses'] else []

        # Create local entry
        local_entry = {
            "key": f"local_{item['id']}",
            "role": "local",
            "content": item["question_context"],
            "id": item["id"],
            "eid": item["eid"],
            "session_id": item["session_id"],
            "create_time": item["create_time"],
        }
        # Create ai entry
        ai_entry = {
            "key": f"ai_{item['id']}",
            "role": "ai",
            "content": item["answer_context"],
            "id": item["id"],
            "eid": item["eid"],
            "session_id": item["session_id"],
            "create_time": item["create_time"],
            "step_responses": item["step_responses"]
        }
        ai_entry['content'] = markdown_link_to_html(ai_entry['content'])
        converted.extend([local_entry, ai_entry])

    return {
        "origin_data": data,
        "view_data": converted
    }

def _extract_json_from_ai_response(data):
    ai_text = data.get("answer", "")
    if not ai_text:
        log.warning("AI response is empty")
        return []
    
    # Check for agent error messages
    if "Fail to call agent" in ai_text or "AgentMCG.run()" in ai_text:
        log.error(f"Agent execution error: {ai_text[:200]}")
        return []
    
    log.debug(f"AI response preview: {ai_text[:200]}...")
    
    # Remove ANSI color codes
    ai_text = re.sub(r'\x1b\[[0-9;]*m', '', ai_text)
    ai_text = re.sub(r'\[\d+;\d+;\d+m', '', ai_text)
    
    # Clean up common prefixes from kirocli/streaming responses
    ai_text = re.sub(r'^>\s*json\s*\n', '', ai_text, flags=re.IGNORECASE)
    ai_text = ai_text.strip()
    
    # Try to extract from markdown code block
    json_match = re.search(r'```(?:json)?\s*\n?(\[.*?\])\s*```', ai_text, re.DOTALL)
    if json_match:
        try:
            return json.loads(json_match.group(1))
        except json.JSONDecodeError:
            pass
    
    # Find JSON array start
    start = ai_text.find('[')
    if start == -1:
        log.warning(f"JSON array start not found, response content: {ai_text[:50]}")
        return []
    
    # Find matching closing bracket using stack
    stack = []
    end = -1
    in_string = False
    escape = False
    
    for i in range(start, len(ai_text)):
        c = ai_text[i]
        
        if escape:
            escape = False
            continue
        
        if c == '\\':
            escape = True
            continue
        
        if c == '"':
            in_string = not in_string
            continue
        
        if in_string:
            continue
        
        if c == '[':
            stack.append('[')
        elif c == ']':
            if not stack:
                continue
            stack.pop()
            if not stack:
                end = i
                break
    
    if end == -1:
        # Response might be truncated, try to reconstruct valid JSON
        end = ai_text.rfind(']')
        if end == -1 or end < start:
            # Try to find last complete object and close the array
            last_brace = ai_text.rfind('}')
            if last_brace > start:
                json_str = ai_text[start:last_brace+1] + ']'
                try:
                    return json.loads(json_str)
                except json.JSONDecodeError:
                    pass
            log.warning("JSON array end not found")
            log.debug(f"Full response text: {ai_text}")
            return []
    
    json_str = ai_text[start:end+1]
    
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        log.error(f"JSON decode failed: {e}")
        log.debug(f"Attempted to parse: {json_str[:500]}")
        return []


def _validate_associative_questions(data):
    if not isinstance(data, list):
        log.error("Associated questions is not a list structure")
        return []

    try:
        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Each item should be a dict")
            if "title" not in item or "content" not in item:
                raise ValueError("Missing title or content field")
            if not isinstance(item["content"], list):
                raise ValueError("content field should be a list")
            for entry in item["content"]:
                if not isinstance(entry, dict) or "text" not in entry:
                    raise ValueError("content should contain dict with text field")
    except Exception as e:
        log.error(f"Associated questions structure validation failed: {e}")
        return []

    return data

class SearchService(BaseService):

    def __init__(self, db_managers):
        super().__init__(db_managers)
        self.primary_db_manager = self.db_managers[0]

    @cost_time_without_pre_log
    def list_agents(self):
        """Query all agent list from t_agent and update description field from introduction.json"""
        base_dir = os.path.abspath(os.path.join(__file__, "..", "..", "..",".."))
        file_path = os.path.join(base_dir, "solu_agent", "introduction.json")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                items = json.load(f)
            intro_map = {item['name']: item for item in items}
        except Exception as e:
            raise Exception(f"Failed to load introduction.json: {e}")

        sql = """
        SELECT id, name, description, key_word, create_time, update_time
        FROM t_agent
        WHERE is_active = 1
        ORDER BY create_time DESC;
        """
        res = self.primary_db_manager.execute_query(sql)
        if not res.success:
            raise Exception(f"Query failed: {res.error['message']}")

        agents = res.data
        for agent in agents:
            name = agent.get("name")
            if name in intro_map:
                intro_data = intro_map[name]
                agent["description"] = intro_data.get('introduction', "(No introduction found)")
                agent["fullName"] = intro_data.get('fullName')
                agent["introduction"] = intro_data.get('introduction')
                agent["releaseTime"] = intro_data.get('releaseTime')
                agent["author"] = intro_data.get('author')
                agent["developer"] = intro_data.get('developer')
                agent["contributor"] = intro_data.get('contributor')
                agent["avatar"] = intro_data.get('avatar')
                agent["visibility"] = intro_data.get('visibility', 'Public')
            else:
                agent["description"] = "(No introduction found)"
                agent["visibility"] = "Public"

        return agents

    @cost_time_without_pre_log
    def list_agents_design(self):
        """Query all agent list (including in development) from t_agent and update description field from introduction.json"""
        base_dir = os.path.abspath(os.path.join(__file__, "..", "..", "..",".."))
        file_path = os.path.join(base_dir, "solu_agent", "introduction.json")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                items = json.load(f)
            intro_map = {item['name']: item for item in items}
        except Exception as e:
            raise Exception(f"Failed to load introduction.json: {e}")

        sql = """
        SELECT id, name, description, key_word, create_time, update_time
        FROM t_agent
        WHERE is_active IN (1, 2)
        ORDER BY create_time DESC;
        """
        res = self.primary_db_manager.execute_query(sql)
        if not res.success:
            raise Exception(f"Query failed: {res.error['message']}")

        agents = res.data
        for agent in agents:
            name = agent.get("name")
            if name in intro_map:
                intro_data = intro_map[name]
                agent["description"] = intro_data.get('introduction', "(No introduction found)")
                agent["fullName"] = intro_data.get('fullName')
                agent["introduction"] = intro_data.get('introduction')
                agent["releaseTime"] = intro_data.get('releaseTime')
                agent["author"] = intro_data.get('author')
                agent["developer"] = intro_data.get('developer')
                agent["contributor"] = intro_data.get('contributor')
                agent["avatar"] = intro_data.get('avatar')
                agent["visibility"] = intro_data.get('visibility', 'Public')
            else:
                agent["description"] = "(No introduction found)"
                agent["visibility"] = "Public"

        return agents

    @cost_time_without_pre_log
    def agent_usage_statistics(self):
        """Count agent invocation statistics"""
        sql = """
        SELECT agent_name, COUNT(*) as call_count
        FROM t_agent_log
        GROUP BY agent_name
        ORDER BY call_count DESC
        """
        res = self.primary_db_manager.execute_query(sql)
        if res.success:
            return res.data
        else:
            raise Exception(f"Query failed: {res.error['message']}")

    @cost_time_without_pre_log
    def find_session_list(self, req: ReqVo.SearchSessionListVo):
        sql_today = f'''
        SELECT
        *
        FROM
        t_session
        WHERE
        eid = '{req.eid}'
        AND status = 1
        AND title != 'New Chat'
        AND update_time IS NOT NULL
        AND update_time >= DATE_FORMAT(NOW(), '%Y-%m-%d 00:00:00')
        ORDER BY
        create_time DESC;
        '''
        sql_week = f'''
        SELECT
        *
        FROM
        t_session
        WHERE
        eid = '{req.eid}'
        AND status = 1
        AND title != 'New Chat'
        AND update_time IS NOT NULL
        AND update_time >= DATE_FORMAT(DATE_SUB(NOW(), INTERVAL 6 DAY), '%Y-%m-%d 00:00:00')
        AND update_time < DATE_FORMAT(NOW(), '%Y-%m-%d 00:00:00')
        ORDER BY
        create_time DESC;
        '''
        sql_weekago = f'''
        SELECT
        *
        FROM
        t_session
        WHERE
        eid = '{req.eid}'
        AND status = 1
        AND title != 'New Chat'
        AND update_time IS NOT NULL
        AND update_time < DATE_SUB(NOW(), INTERVAL 1 WEEK)
        ORDER BY
        create_time DESC
        LIMIT 100;
        '''
        res_today = self.primary_db_manager.execute_query(sql_today)
        res_week = self.primary_db_manager.execute_query(sql_week)
        res_weekago = self.primary_db_manager.execute_query(sql_weekago)
        if res_today.success and res_week.success and res_weekago.success:
            result = [res_today,res_week,res_weekago]
            return result
        else:
            raise Exception(f"[find_session_list] Query failed: {res_today.error['message']}")

    @cost_time_without_pre_log
    def add_session(self, req: ReqVo.SearchSessionAddVo):
        # Create session
        session_id = _add_session(self.primary_db_manager, req.eid, "New Chat")
        if session_id:
            return session_id
        else:
            raise Exception("Failed to create session")

    @cost_time_without_pre_log
    def delete_session(self, req: ReqVo.SearchDelSessionVo):

        db_manager = self.primary_db_manager

        @db_manager.transactional
        def __delete(session_id, session: Session):
            # Logical delete session by updating status field to 0 for all records with session_id
            db_manager.execute_update(
                "UPDATE t_session SET status = 0 WHERE id = :session_id",
                {"session_id": session_id},
                session=session
            )
            # Logical delete chat_history by updating status field to 0 for all records with session_id
            db_manager.execute_update(
                "UPDATE t_session_chat_history SET status = 0 WHERE session_id = :session_id",
                {"session_id": session_id},
                session=session
            )

        __delete(req.sessionId)

    @cost_time_without_pre_log
    def chat(self, req: ReqVo.SearchChatVo):

        db_manager = self.primary_db_manager

        eid = req.eid
        chat_history = req.chatHistory
        session_id = req.sessionId
        llm = req.llm
        agent = req.agent
        mkr_mode = req.mkrMode
        print(f"DEBUG SearchService.chat(): mkr_mode={mkr_mode}")

        # Get last object from req.chatHistory
        latest_chat = chat_history[-1]
        question_context = latest_chat.get('question')
        
        if agent.startswith("@"):
            agent = agent[1:]
        #print("@"*50)
        #print(agent)

        # 1. Check if session_id exists, if not, create new session
        if not session_id:
            # Create new session
            session_id = _add_session(db_manager, eid, question_context)
        else:
            # Update session title to latest question
            _update_session_title(db_manager, session_id, question_context)

            # Get records from chat_history list where id is not null and status is 0
            to_delete_chat_history_ids = [item["id"] for item in chat_history if
                                          item.get("id") is not None and item.get("status") == 0]
            log.debug(f"to_delete_chat_history_ids: {to_delete_chat_history_ids}")
            # Batch update status to 0 for records with non-null id in chat_history
            if to_delete_chat_history_ids:
                _update_chat_history_status(db_manager, to_delete_chat_history_ids)

        # 2. Send question request
        question_prompt, answer, step_responses = _chat_request(
            llm=llm,
            chat_history=chat_history,
            agent=agent,
            mkr_mode=mkr_mode,
        )

        # 3. Save chat record and additional_info based on remote call result
        if answer:
            backend_agent = get_backend_agent(agent)
            _save_chat_history(
                db_manager=db_manager,
                eid=eid,
                session_id=session_id,
                question_context=question_context,
                question_prompt=question_prompt,
                answer=answer,
                agent=backend_agent,
                step_responses=step_responses
            )

            # 4. Query all conversation records of latest session
            session_chat_history = _find_chat_history(db_manager, session_id)
            # chat_history[-1]['answer'] = answer

            return _format_chat_history(session_chat_history)

        else:
            raise Exception(f"Failed to get answer from ChatBot")

    @cost_time_without_pre_log
    def find_chat_history(self, req: ReqVo.SearchChatListVo):
        session_id = req.sessionId
        if session_id:
            sql_value = "SELECT * FROM t_session_chat_history WHERE session_id = :session_id AND status = 1 order by create_time asc "
            res = self.primary_db_manager.execute_query(sql_value, {"session_id": session_id})
            if res.success:
                return _format_chat_history(res.data)
            else:
                raise Exception(f"Query failed: {res.error['message']}")
        else:
            raise Exception("session_id is required")

    async def generate_associated_questions(self, req: ReqVo.SearchAssociatedQuestionVo):
        question = req.question
        agent = req.agent
        
        if not question:
            return []

        prompt = f"""
Generate 3 topic groups of related follow-up questions for: "{question}"

Output ONLY a JSON array with this exact structure (no markdown, no explanations):

[
{{"title": "Topic 1", "content": [{{"text": "Q1a"}}, {{"text": "Q1b"}}, {{"text": "Q1c"}}]}},
{{"title": "Topic 2", "content": [{{"text": "Q2a"}}, {{"text": "Q2b"}}, {{"text": "Q2c"}}]}},
{{"title": "Topic 3", "content": [{{"text": "Q3a"}}, {{"text": "Q3b"}}, {{"text": "Q3c"}}]}}
]

Requirements:
- Exactly 3 topic groups
- Each group has a short topic title and exactly 3 sub-questions in content
- All questions should be natural follow-ups
- Valid JSON only
- No extra text
- Keep questions concise and relevant
"""

        try:
            from ericai import AsyncEricAI
            client = AsyncEricAI()
            response = await client.chat.completions.create(
                model="Qwen/Qwen2.5-32B-Instruct",
                messages=[{"role": "user", "content": prompt}],
                stream=False,
                temperature=0.7
            )
            answer_text = response.choices[0].message.content
            if not answer_text:
                log.warning("ericAI returned empty response for associated questions")
                return []
            
            answer = _extract_json_from_ai_response({"answer": answer_text})
            if not answer:
                log.warning("No JSON extracted from AI response")
                return []
            return _validate_associative_questions(answer)

        except Exception as e:
            import traceback
            log.error(f"Failed to generate associated questions: {e}\n{traceback.format_exc()}")
            return []

    @cost_time_without_pre_log
    def feedback(self, req: ReqVo.SearchFeedbackVo):
        chat_id = req.chatId
        rating = req.rating
        comment = req.comment

        update_res = self.primary_db_manager.execute_update(
            """
            UPDATE t_session_chat_history
            SET rating = :rating,
                comment = :comment,
                update_time = CURRENT_TIMESTAMP
            WHERE id = :chat_id
            """,
            {
                "rating": rating,
                "comment": comment,
                "chat_id": chat_id,
            }
        )

        if update_res.success:
            log.info(f"Feedback updated: chat_id={chat_id}, rating={rating}")
            return {"success": True, "message": "Feedback submitted"}

        raise Exception(f"Failed to update feedback: {update_res.error['message']}")

    @cost_time_without_pre_log
    def save_aborted_chat(self, req: ReqVo.SearchChatVo):
        db_manager = self.primary_db_manager
        
        eid = req.eid
        session_id = req.sessionId
        chat_history = req.chatHistory
        agent = req.agent
        
        if not session_id or not chat_history:
            raise Exception("session_id and chatHistory are required")
        
        latest_chat = chat_history[-1]
        question_context = latest_chat.get('question')
        answer = latest_chat.get('answer', '')
        
        if agent and agent.startswith('@'):
            agent = agent[1:]
        
        backend_agent = get_backend_agent(agent)
        
        # Extract clean question for question_prompt
        clean_question = question_context
        question_lines = clean_question.split('\n')
        if len(question_lines) > 1 and '✨' in question_lines[0]:
            clean_question = '\n'.join(question_lines[1:])
        
        # Update session title with latest question (with meta)
        _update_session_title(db_manager, session_id, question_context)
        
        _save_chat_history(
            db_manager=db_manager,
            eid=eid,
            session_id=session_id,
            question_context=question_context,
            question_prompt=clean_question,
            answer=answer,
            agent=backend_agent,
            step_responses=[]
        )
        
        return {"success": True, "message": "Aborted chat saved"}

    @cost_time_without_pre_log
    def update_chat_answer(self, req: ReqVo.UpdateChatAnswerVo):
        chat_id = req.chatId
        answer = req.answer
        
        if not chat_id or not answer:
            raise Exception("chatId and answer are required")
        
        update_res = self.primary_db_manager.execute_update(
            """
            UPDATE t_session_chat_history
            SET answer_context = :answer,
                update_time = CURRENT_TIMESTAMP
            WHERE id = :chat_id
            """,
            {
                "answer": answer,
                "chat_id": chat_id,
            }
        )
        
        if update_res.success:
            log.info(f"Chat answer updated: chat_id={chat_id}")
            return {"success": True, "message": "Chat answer updated"}
        
        raise Exception(f"Failed to update chat answer: {update_res.error['message']}")

    @cost_time_without_pre_log
    def update_session_title(self, req: ReqVo.UpdateSessionTitleVo):
        session_id = req.sessionId
        title = req.title
        
        if not session_id or not title:
            raise Exception("sessionId and title are required")
        
        update_res = self.primary_db_manager.execute_update(
            """
            UPDATE t_session
            SET title = :title,
                update_time = CURRENT_TIMESTAMP
            WHERE id = :session_id
            """,
            {
                "title": title,
                "session_id": session_id,
            }
        )
        
        if update_res.success:
            log.info(f"Session title updated: session_id={session_id}")
            return {"success": True, "message": "Session title updated"}
        
        raise Exception(f"Failed to update session title: {update_res.error['message']}")