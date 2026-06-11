from backend.common.cost_time_decorator import cost_time_without_pre_log
from backend.service.BaseService import BaseService
from backend.entity.base.Log import log
from backend.common.agent_config import KIROCLI_MODELS


class PromptService(BaseService):

    def __init__(self, db_managers):
        super().__init__(db_managers)
        self.primary_db_manager = self.db_managers[0]

    @cost_time_without_pre_log
    def list_prompts(self, eid=None, solu_group=None):
        if eid:
            # Check if user is super user
            is_super_user = solu_group == 'Solu-Group101'
            
            if is_super_user:
                # Super users see: own prompts + public active prompts + all pending approval prompts
                sql = """
                SELECT id, name, description, prompt as content, eid, user_name, public, is_active, 
                       backup_name, backup_description, backup_prompt, modified_by_eid, create_time, update_time
                FROM t_prompt
                WHERE (eid = :eid OR (public = 1 AND is_active = 1) OR (public = 1 AND is_active = 0))
                ORDER BY create_time DESC
                """
            else:
                # Regular users see: own prompts + others' public active prompts + pending approval with backup data
                sql = """
                SELECT id, name, description, prompt as content, eid, user_name, public, is_active,
                       backup_name, backup_description, backup_prompt, modified_by_eid, create_time, update_time
                FROM t_prompt
                WHERE (eid = :eid OR (public = 1 AND is_active = 1) OR (public = 1 AND is_active = 0))
                ORDER BY create_time DESC
                """
            res = self.primary_db_manager.execute_query(sql, {"eid": eid})
            
            # For non-super users, replace pending approval prompts with backup data
            if not is_super_user and res.success:
                for prompt in res.data:
                    # If it's a pending approval prompt
                    if prompt['public'] == 1 and prompt['is_active'] == 0:
                        # If modified by super user, show backup to everyone including owner
                        # If modified by owner, show pending to owner only
                        modified_by_super = prompt.get('modified_by_eid') and prompt.get('modified_by_eid') != prompt['eid']
                        if modified_by_super or prompt['eid'] != eid:
                            if prompt.get('backup_name'):
                                prompt['name'] = prompt['backup_name']
                                prompt['description'] = prompt['backup_description']
                                prompt['content'] = prompt['backup_prompt']
                                prompt['is_active'] = 1  # Show as active to other users
        else:
            sql = """
            SELECT id, name, description, prompt as content, eid, user_name, public, is_active,
                   backup_name, backup_description, backup_prompt, modified_by_eid, create_time, update_time
            FROM t_prompt
            WHERE public = 1 AND is_active = 1
            ORDER BY create_time DESC
            """
            res = self.primary_db_manager.execute_query(sql)
        
        if res.success:
            return res.data
        else:
            raise Exception(f"Query failed: {res.error['message']}")

    @cost_time_without_pre_log
    def add_prompt(self, name, eid, public, prompt, description=None, user_name=None):
        is_active = 0 if public else 1
        
        insert_res = self.primary_db_manager.execute_insert(
            """
            INSERT INTO t_prompt (name, eid, user_name, public, prompt, description, is_active)
            VALUES (:name, :eid, :user_name, :public, :prompt, :description, :is_active)
            """,
            {
                "name": name,
                "eid": eid,
                "user_name": user_name,
                "public": 1 if public else 0,
                "prompt": prompt,
                "description": description,
                "is_active": is_active
            }
        )
        if insert_res.success:
            log.info(f"Prompt added: {name}")
            return insert_res.data['inserted_id']
        else:
            raise Exception(f"Insert failed: {insert_res.error['message']}")

    @cost_time_without_pre_log
    def delete_prompt(self, prompt_id, eid):
        user_sql = "SELECT solu_group FROM t_sys_user WHERE eid = :eid"
        user_res = self.primary_db_manager.execute_query(user_sql, {"eid": eid})
        is_super_user = user_res.success and user_res.data and user_res.data[0].get('solu_group') == 'Solu-Group101'
        
        if is_super_user:
            # Super user can delete any prompt
            delete_res = self.primary_db_manager.execute_update(
                "DELETE FROM t_prompt WHERE id = :id",
                [{"id": prompt_id}]
            )
        else:
            # Regular user can only delete their own prompts
            delete_res = self.primary_db_manager.execute_update(
                "DELETE FROM t_prompt WHERE id = :id AND eid = :eid",
                [{"id": prompt_id, "eid": eid}]
            )
        
        if delete_res.success:
            log.info(f"Prompt deleted: {prompt_id} by {eid}")
            return True
        else:
            raise Exception(f"Delete failed: {delete_res.error['message']}")

    @cost_time_without_pre_log
    def update_prompt(self, prompt_id, eid, name, description, public, prompt, solu_group=None):
        is_super_user = solu_group == 'Solu-Group101'
        
        if is_super_user:
            current_sql = "SELECT public, is_active, name, description, prompt, user_name, eid FROM t_prompt WHERE id = :id AND public = 1"
            current_res = self.primary_db_manager.execute_query(current_sql, {"id": prompt_id})
            if not current_res.success or not current_res.data:
                current_sql = "SELECT public, is_active, name, description, prompt, user_name, eid FROM t_prompt WHERE id = :id AND eid = :eid"
                current_res = self.primary_db_manager.execute_query(current_sql, {"id": prompt_id, "eid": eid})
        else:
            # Regular user can only update their own prompts
            current_sql = "SELECT public, is_active, name, description, prompt, user_name, eid FROM t_prompt WHERE id = :id AND eid = :eid"
            current_res = self.primary_db_manager.execute_query(current_sql, {"id": prompt_id, "eid": eid})
        
        if not current_res.success or not current_res.data:
            raise Exception("Prompt not found or you don't have permission to update it")
        
        current_prompt = current_res.data[0]
        is_public_approved = current_prompt['public'] == 1 and current_prompt['is_active'] == 1
        original_eid = current_prompt['eid']
        
        # Get user_name if not exists
        user_name = current_prompt.get('user_name')
        if not user_name:
            user_res = self.primary_db_manager.execute_query("SELECT user_name FROM t_sys_user WHERE eid = :eid", {"eid": original_eid})
            user_name = user_res.data[0]['user_name'] if user_res.success and user_res.data else None
        
        if is_public_approved:
            if is_super_user and not public:
                # Super user changing public to private - direct update without approval
                update_res = self.primary_db_manager.execute_update(
                    """
                    UPDATE t_prompt 
                    SET public = 0, is_active = 1, user_name = :user_name,
                        backup_name = NULL, backup_description = NULL, backup_prompt = NULL, modified_by_eid = NULL
                    WHERE id = :id
                    """,
                    [{
                        "id": prompt_id,
                        "user_name": user_name
                    }]
                )
                if update_res.success:
                    log.info(f"Super user changed public prompt to private: {prompt_id} by {eid}")
                    return True
                else:
                    raise Exception(f"Update failed: {update_res.error['message']}")
            else:
                # Editing an approved public prompt - backup and set to pending
                update_res = self.primary_db_manager.execute_update(
                    """
                    UPDATE t_prompt 
                    SET name = :name, description = :description, prompt = :prompt, is_active = 0, user_name = :user_name,
                        backup_name = :backup_name, backup_description = :backup_description, backup_prompt = :backup_prompt,
                        modified_by_eid = :modified_by_eid
                    WHERE id = :id
                    """,
                    [{
                        "id": prompt_id,
                        "name": name,
                        "description": description,
                        "prompt": prompt,
                        "user_name": user_name,
                        "backup_name": current_prompt['name'],
                        "backup_description": current_prompt['description'],
                        "backup_prompt": current_prompt['prompt'],
                        "modified_by_eid": eid
                    }]
                )
                if update_res.success:
                    log.info(f"Public prompt updated and set to pending: {prompt_id} by {eid}")
                    return True
                else:
                    raise Exception(f"Update failed: {update_res.error['message']}")
        else:
            # Normal update logic (including rejected prompts with is_active=-1)
            is_active = 0 if public else 1
            update_res = self.primary_db_manager.execute_update(
                """
                UPDATE t_prompt 
                SET name = :name, description = :description, public = :public, 
                    prompt = :prompt, is_active = :is_active, user_name = :user_name,
                    backup_name = NULL, backup_description = NULL, backup_prompt = NULL, modified_by_eid = NULL
                WHERE id = :id
                """,
                [{
                    "id": prompt_id,
                    "name": name,
                    "description": description,
                    "public": 1 if public else 0,
                    "prompt": prompt,
                    "is_active": is_active,
                    "user_name": user_name
                }]
            )
            if update_res.success:
                log.info(f"Prompt updated: {prompt_id} by {eid}, public={public}, is_active={is_active}")
                return True
            else:
                raise Exception(f"Update failed: {update_res.error['message']}")

    @cost_time_without_pre_log
    def approve_prompt(self, prompt_id, eid):
        user_sql = "SELECT solu_group FROM t_sys_user WHERE eid = :eid"
        user_res = self.primary_db_manager.execute_query(user_sql, {"eid": eid})
        if not user_res.success or not user_res.data or user_res.data[0].get('solu_group') != 'Solu-Group101':
            raise Exception("Only super users can approve prompts")
        
        # Set is_active=1 and clear backup fields
        update_res = self.primary_db_manager.execute_update(
            """
            UPDATE t_prompt 
            SET is_active = 1, backup_name = NULL, backup_description = NULL, backup_prompt = NULL 
            WHERE id = :id
            """,
            [{"id": prompt_id}]
        )
        if update_res.success:
            log.info(f"Prompt approved: {prompt_id} by {eid}")
            return True
        else:
            raise Exception(f"Approve failed: {update_res.error['message']}")

    @cost_time_without_pre_log
    def reject_prompt(self, prompt_id, eid):
        user_sql = "SELECT solu_group FROM t_sys_user WHERE eid = :eid"
        user_res = self.primary_db_manager.execute_query(user_sql, {"eid": eid})
        if not user_res.success or not user_res.data or user_res.data[0].get('solu_group') != 'Solu-Group101':
            raise Exception("Only super users can reject prompts")
        
        # Get prompt data to check if it has backup
        prompt_sql = "SELECT backup_name, backup_description, backup_prompt FROM t_prompt WHERE id = :id"
        prompt_res = self.primary_db_manager.execute_query(prompt_sql, {"id": prompt_id})
        
        if prompt_res.success and prompt_res.data and prompt_res.data[0].get('backup_name'):
            # Has backup - restore from backup
            update_res = self.primary_db_manager.execute_update(
                """
                UPDATE t_prompt 
                SET name = backup_name, description = backup_description, prompt = backup_prompt,
                    public = 1, is_active = 1,
                    backup_name = NULL, backup_description = NULL, backup_prompt = NULL
                WHERE id = :id
                """,
                [{"id": prompt_id}]
            )
            if update_res.success:
                log.info(f"Prompt rejected and restored from backup: {prompt_id} by {eid}")
                return True
            else:
                raise Exception(f"Reject failed: {update_res.error['message']}")
        else:
            # No backup - change to private with rejected status
            update_res = self.primary_db_manager.execute_update(
                "UPDATE t_prompt SET public = 0, is_active = -1 WHERE id = :id",
                [{"id": prompt_id}]
            )
            if update_res.success:
                log.info(f"Prompt rejected and changed to private: {prompt_id} by {eid}")
                return True
            else:
                raise Exception(f"Reject failed: {update_res.error['message']}")

    @cost_time_without_pre_log
    def prompt_chat(self, prompt_id, eid, question, llm, chat_history=None, session_id=None, question_with_meta=None):
        import requests
        import re
        import json
        from backend.settings import solu_gen_controller_settings
        from datetime import datetime
        
        if chat_history is None:
            chat_history = []
        
        # Get prompt info
        sql = "SELECT name, prompt FROM t_prompt WHERE id = :id"
        res = self.primary_db_manager.execute_query(sql, {"id": prompt_id})
        if not res.success or not res.data:
            raise Exception(f"Prompt not found: {prompt_id}")
        
        prompt_name = res.data[0]['name']
        prompt_content = res.data[0]['prompt']
        
        # Add formatting instruction to prompt content
        formatting_instruction = "\n\n---\n\n📝 **IMPORTANT - Response Formatting Requirements (MANDATORY):**\n\n⚠️ **YOU MUST use Markdown formatting in ALL responses!**\n\nRequired formatting elements:\n- ✅ Use relevant emojis to enhance readability and engagement\n- ✅ Structure with clear headers - MUST use H1 (#), H2 (##), H3 (###), H4 (####), H5 (#####), H6 (######) for hierarchical organization\n- ✅ Apply **bold** for emphasis and *italic* for secondary emphasis\n- ✅ Use bullet points (•) or numbered lists (1, 2, 3) for clarity\n- ✅ Use code blocks with ```language``` for code examples\n- ✅ Add horizontal rules (---) for visual separation between topics\n- ✅ Break down complex information into digestible chunks\n- ✅ Use tables when presenting structured data\n\n❌ **DO NOT** provide plain text responses without Markdown formatting!"
        enhanced_prompt_content = prompt_content + formatting_instruction
        
        # Build messages with chat history
        messages = []
        messages.append({"role": "system", "content": enhanced_prompt_content})
        
        for item in chat_history:
            if item.get('question'):
                messages.append({"role": "user", "content": item['question']})
            if item.get('answer'):
                messages.append({"role": "assistant", "content": item['answer']})
        
        messages.append({"role": "user", "content": question})
        
        try:
            if llm in KIROCLI_MODELS:
                # Use kirocli
                formatted_prompt = ""
                for msg in messages:
                    if msg['role'] == 'system':
                        formatted_prompt += f"{msg['content']}\n\n"
                    elif msg['role'] == 'user':
                        formatted_prompt += f"User: {msg['content']}\n\n"
                    elif msg['role'] == 'assistant':
                        formatted_prompt += f"Assistant: {msg['content']}\n\n"
                
                response = requests.post(
                    f"http://localhost:{solu_gen_controller_settings.server_port}/solu/kirocli/chat",
                    json={
                        "message": formatted_prompt.strip(),
                        "model": llm if llm != "Auto" else "claude-sonnet-4.5",
                        "stream": False
                    },
                    timeout=90
                )
                if response.status_code != 200:
                    log.error(f"kirocli error {response.status_code}: {response.text}")
                    raise Exception(f"kirocli request failed: {response.status_code}")
                api_response = response.json()
                answer = api_response.get('response', '')
                import html
                answer = html.unescape(answer)
                answer = re.sub(r'\x1b\[[0-9;]*m', '', answer)
                answer = re.sub(r'\[\d+;\d+;\d+m', '', answer)
                answer = re.sub(r'</?blockquote[^>]*>', '', answer, flags=re.IGNORECASE)
                answer = re.sub(r'</?p[^>]*>', '', answer, flags=re.IGNORECASE)
                answer = answer.strip()
            else:
                response = requests.post(
                    f"http://localhost:{solu_gen_controller_settings.server_port}/solu/ericai/chat",
                    json={
                        "model": llm,
                        "messages": messages,
                        "stream": False,
                        "temperature": 0.5
                    },
                    timeout=90
                )
                
                if response.status_code != 200:
                    log.error(f"ericAI error {response.status_code}: {response.text}")
                    raise Exception(f"ericAI request failed: {response.status_code}")
                
                api_response = response.json()
                answer = api_response.get('data', {}).get('content', '')
            
            # Save to database if session_id provided
            if session_id:
                now = datetime.now()
                timeStr = now.strftime('%H:%M:%S')
                answer_with_meta = f'<div class="answer-meta">✨ {prompt_name} · {timeStr}</div>\n{answer}'
                question_to_save = question_with_meta if question_with_meta else f'✨ Ask {prompt_name} · {timeStr}\n{question}'
                session_title = question_to_save if not chat_history else question
                update_res = self.primary_db_manager.execute_update(
                    "UPDATE t_session SET title = :title WHERE id = :session_id",
                    [{"title": session_title, "session_id": session_id}],
                    batch_size=100
                )
                if not update_res.success:
                    log.warning(f"Failed to update session title: {update_res.error['message']}")

                insert_res = self.primary_db_manager.execute_insert(
                    """
                    INSERT INTO t_session_chat_history
                        (eid, session_id, question_context, question_prompt, answer_context, step_responses, agent)
                    VALUES
                        (:eid, :session_id, :question_context, :question_prompt, :answer_context, :step_responses, :agent)
                    """,
                    {
                        "eid": eid,
                        "session_id": session_id,
                        "question_context": question_to_save,
                        "question_prompt": question,
                        "answer_context": answer_with_meta,
                        "agent": prompt_name,
                        "step_responses": json.dumps([]),
                    }
                )
                
                if not insert_res.success:
                    log.error(f"Failed to save chat history: {insert_res.error['message']}")
                else:
                    log.info(f"Prompt chat saved: session_id={session_id}, prompt={prompt_name}, question_saved={question_to_save[:50]}")
            
            log.info(f"Prompt chat completed: prompt={prompt_name}, answer_length={len(answer)}")
            return answer
        except Exception as e:
            log.error(f"Prompt chat failed: {e}")
            raise Exception(f"Prompt chat failed: {str(e)}")

    async def prompt_chat_stream(self, prompt_id, eid, question, llm, chat_history=None, session_id=None):
        import re
        import json
        import aiohttp
        from backend.settings import solu_gen_controller_settings
        from datetime import datetime
        
        if chat_history is None:
            chat_history = []
        
        sql = "SELECT name, prompt FROM t_prompt WHERE id = :id"
        res = self.primary_db_manager.execute_query(sql, {"id": prompt_id})
        if not res.success or not res.data:
            raise Exception(f"Prompt not found: {prompt_id}")
        
        prompt_name = res.data[0]['name']
        prompt_content = res.data[0]['prompt']
        
        formatting_instruction = "\n\n---\n\n📝 **IMPORTANT - Response Formatting Requirements (MANDATORY):**\n\n⚠️ **YOU MUST use Markdown formatting in ALL responses!**\n\nRequired formatting elements:\n- ✅ Use relevant emojis to enhance readability and engagement\n- ✅ Structure with clear headers - MUST use H1 (#), H2 (##), H3 (###), H4 (####), H5 (#####), H6 (######) for hierarchical organization\n- ✅ Apply **bold** for emphasis and *italic* for secondary emphasis\n- ✅ Use bullet points (•) or numbered lists (1, 2, 3) for clarity\n- ✅ Use code blocks with ```language``` for code examples\n- ✅ Add horizontal rules (---) for visual separation between topics\n- ✅ Break down complex information into digestible chunks\n- ✅ Use tables when presenting structured data\n\n❌ **DO NOT** provide plain text responses without Markdown formatting!"
        enhanced_prompt_content = prompt_content + formatting_instruction
        
        messages = []
        messages.append({"role": "system", "content": enhanced_prompt_content})
        
        # Clean metadata from chat history before sending to LLM
        for item in chat_history:
            if item.get('question'):
                clean_question = item['question']
                question_lines = clean_question.split('\n')
                if len(question_lines) > 1 and '✨' in question_lines[0]:
                    clean_question = '\n'.join(question_lines[1:])
                messages.append({"role": "user", "content": clean_question})
            if item.get('answer'):
                clean_answer = item['answer']
                meta_regex = r'^<div class="answer-meta">✨\s*(.+?)\s*·\s*([\d:]+)</div>\n'
                clean_answer = re.sub(meta_regex, '', clean_answer)
                messages.append({"role": "assistant", "content": clean_answer})
        
        # Clean metadata from current question before sending to LLM
        clean_current_question = question
        question_lines = clean_current_question.split('\n')
        if len(question_lines) > 1 and '✨' in question_lines[0]:
            clean_current_question = '\n'.join(question_lines[1:])
        messages.append({"role": "user", "content": clean_current_question})
        
        full_answer = ""
        
        try:
            if llm in KIROCLI_MODELS:
                # Format messages for kirocli
                formatted_prompt = ""
                for msg in messages:
                    if msg['role'] == 'system':
                        formatted_prompt += f"{msg['content']}\n\n"
                    elif msg['role'] == 'user':
                        formatted_prompt += f"User: {msg['content']}\n\n"
                    elif msg['role'] == 'assistant':
                        formatted_prompt += f"Assistant: {msg['content']}\n\n"
                
                # Call kirocli streaming endpoint using aiohttp
                url = f"http://localhost:{solu_gen_controller_settings.server_port}/solu/kirocli/chat"
                payload = {
                    "message": formatted_prompt.strip(),
                    "model": llm if llm != "Auto" else "claude-sonnet-4.5",
                    "stream": True
                }
                
                import html
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, json=payload, timeout=aiohttp.ClientTimeout(total=180)) as response:
                        if response.status != 200:
                            error_text = await response.text()
                            log.error(f"kirocli request failed: {response.status} - {error_text}")
                            raise Exception(f"kirocli request failed: {response.status}")
                        
                        async for chunk_bytes in response.content.iter_chunked(100):
                            if chunk_bytes:
                                chunk = chunk_bytes.decode('utf-8', errors='ignore')
                                
                                # Clean ANSI codes and HTML
                                cleaned = html.unescape(chunk)
                                cleaned = re.sub(r'\x1b\[[0-9;]*m', '', cleaned)
                                cleaned = re.sub(r'\[\d+;\d+;\d+m', '', cleaned)
                                #cleaned = re.sub(r'</?blockquote[^>]*>', '', cleaned, flags=re.IGNORECASE)
                                cleaned = re.sub(r'</?p[^>]*>', '', cleaned, flags=re.IGNORECASE)
                                cleaned = re.sub(r'^>\s*', '', cleaned, flags=re.MULTILINE)
                                full_answer += cleaned
                                
                                yield cleaned
            else:
                url = f"http://localhost:{solu_gen_controller_settings.server_port}/solu/ericai/chat"
                payload = {
                    "model": llm,
                    "messages": messages,
                    "stream": True,
                    "temperature": 0.5
                }
                
                async with aiohttp.ClientSession() as session:
                    async with session.post(url, json=payload, timeout=aiohttp.ClientTimeout(total=180)) as response:
                        if response.status != 200:
                            error_text = await response.text()
                            log.error(f"ericAI request failed: {response.status} - {error_text}")
                            raise Exception(f"ericAI request failed: {response.status}")
                        
                        async for chunk_bytes in response.content.iter_chunked(100):
                            if chunk_bytes:
                                chunk = chunk_bytes.decode('utf-8', errors='ignore')
                                if chunk:
                                    full_answer += chunk
                                    yield chunk
            
            # Note: Database saving is handled by frontend via saveAbortedChat or after streaming completes
            # This matches the agent mode behavior where frontend controls when to save
        except Exception as e:
            log.error(f"Prompt chat stream failed: {e}", exc_info=True)
            raise Exception(f"Prompt chat stream failed: {str(e)}")
