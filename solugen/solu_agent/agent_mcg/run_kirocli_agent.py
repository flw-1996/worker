import sys, os, re, time, subprocess
from typing import Dict, List

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(parent_dir)

for path in [current_dir, parent_dir, root_dir]:
    if path not in sys.path:
        sys.path.insert(0, path)

from conf.manager import Config
from common.logger import logger
from llm import KiroLLM
import solu_agent.agent_mcg.prompt.template_prompt_bak1205 as pt

from agent_mcg.tools.question_analyzer import is_moshell_coding_question
from agent_mcg.tools.prompt_formatter import format_history_text, format_answer, format_general_answer
from agent_mcg.tools.token_calculator import calculate_token_percentage, format_token_info, estimate_tokens

try:
    from api.backend.settings import solu_gen_controller_settings
    DEFAULT_PORT = solu_gen_controller_settings.server_port
except ImportError:
    DEFAULT_PORT = 5000


class AgentMCG:
    
    def introduction(self) -> str:
        return pt.introduction
    
    def _calculate_context_tokens(self) -> int:
        try:
            prompt_tokens = estimate_tokens(pt.combined_prompt)

            context_dir = os.path.join(current_dir, 'context', 'q_cli_format')
            context_tokens = 0
            if os.path.exists(context_dir):
                for filename in os.listdir(context_dir):
                    if filename.endswith('.md'):
                        filepath = os.path.join(context_dir, filename)
                        with open(filepath, 'r', encoding='utf-8') as f:
                            content = f.read()
                            context_tokens += estimate_tokens(content)
            
            return prompt_tokens + context_tokens
        except Exception as e:
            logger.warning(f"Failed to calculate context tokens: {e}")
            return 55000  # Fallback estimate
    
    def __init__(self, llm_url: str = None, model: str = "claude-sonnet-4.5", agent: str = "mcg"):
        if llm_url is None:
            llm_url = f"http://localhost:{DEFAULT_PORT}/solu"
        logger.debug(f"Creating {self.__class__.__name__}")
        self.context_tokens = 0
        
        # script_dir = os.path.join(current_dir, 'kirocli')
        # try:
        #     subprocess.run(['python', 'convert_templates_to_kirocli_format.py'], cwd=script_dir, check=True, capture_output=True, text=True)
        #     logger.info("Template conversion completed successfully")
        # except subprocess.CalledProcessError as e:
        #     logger.error(f"Template conversion failed: {e.stderr}")
        #     raise RuntimeError(f"Failed to convert templates: {e.stderr}")
        # 
        # try:
        #     subprocess.run(['python', 'update_agent_mcg_to_kirocli.py'], cwd=script_dir, check=True, capture_output=True, text=True)
        #     logger.info("Agent deployment completed successfully")
        # except subprocess.CalledProcessError as e:
        #     logger.error(f"Agent deployment failed: {e.stderr}")
        #     raise RuntimeError(f"Failed to deploy agent: {e.stderr}")
        # 
        # try:
        #     subprocess.run(['python', 'update_agent_mcg_knowledge.py'], cwd=script_dir, check=True, capture_output=True, text=True)
        #     logger.info("Agent knowledge update completed successfully")
        # except subprocess.CalledProcessError as e:
        #     logger.error(f"Agent knowledge update failed: {e.stderr}")
        #     raise RuntimeError(f"Failed to update agent knowledge: {e.stderr}")
        
        try:
            self.llm = KiroLLM(
                base_url=llm_url,
                model=model,
                agent=agent,
                timeout=120,
            )
            logger.info(f"Kiro LLM initialized with URL: {llm_url}, model: {model or 'default'}")
            
            self.context_tokens = self._calculate_context_tokens()
            logger.info(f"Estimated context tokens: {self.context_tokens:,}")
        except Exception as e:
            logger.error(f"Failed to initialize KiroLLM: {e}")
            raise
    
    def _build_prompt(self, question: str, chat_history: List[Dict], is_coding: bool) -> str:
        recent_history = chat_history[-4:] if len(chat_history) > 4 else chat_history
        chat_history_text = format_history_text(recent_history)
        prompt = question + chat_history_text
        
        user_tokens = calculate_token_percentage(prompt)
        estimated_total = user_tokens['token_count'] + self.context_tokens
        
        token_info = calculate_token_percentage(prompt)
        token_info['token_count'] = estimated_total
        token_info['percentage'] = round((estimated_total / token_info['max_tokens']) * 100, 1)
        token_info['remaining'] = token_info['max_tokens'] - estimated_total
        token_text = format_token_info(token_info)
        
        prompt = prompt.replace("{token_percentage}", token_text)
        
        return prompt

    def run(self, question: str, chat_history: List[Dict] = None) -> Dict:
        if chat_history is None:
            chat_history = []
        
        try:
            is_coding = is_moshell_coding_question(question)
            logger.debug(f"Question type: {'coding' if is_coding else 'general'}")
            
            prompt = self._build_prompt(question, chat_history, is_coding)
            logger.info(f"Sending prompt to Kiro CLI: {question[:100]}...")
            raw_answer = self.llm.invoke(prompt)
            if is_coding:
                answer = format_answer(raw_answer)
            else:
                answer = format_general_answer(raw_answer)
            
            logger.debug(f"Generated response: {answer[:200]}...")

            updated_history = chat_history + [
                {"type": "human", "content": question},
                {"type": "ai", "content": answer}
            ]
            
            return {
                "answer": answer,
                "sources": [],
                "chat_history": updated_history
            }
            
        except Exception as e:
            logger.error(f"Error in agent run: {e}", exc_info=True)
            return {
                "answer": f"Error: {str(e)}",
                "sources": [],
                "chat_history": chat_history
            }
