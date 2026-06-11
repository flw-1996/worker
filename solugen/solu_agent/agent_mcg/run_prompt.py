import sys, os, re, time
from typing import Dict, List

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
root_dir = os.path.dirname(parent_dir)

for path in [current_dir, parent_dir, root_dir]:
    if path not in sys.path:
        sys.path.insert(0, path)

from common.logger import logger
from llm.kiro_llm import KiroLLM
import solu_agent.agent_mcg.prompt.template_prompt_bak1205 as pt
import solu_agent.agent_mcg.template_moshell_code as ct
import solu_agent.agent_mcg.context.moshell_grammar as mg

from agent_mcg.tools.question_analyzer import is_moshell_coding_question
from agent_mcg.tools.prompt_formatter import format_history_text, format_answer, format_general_answer, format_templates_to_markdown
from agent_mcg.tools.token_calculator import calculate_token_percentage, format_token_info

try:
    from api.backend.settings import solu_gen_controller_settings
    DEFAULT_PORT = solu_gen_controller_settings.server_port
except ImportError:
    DEFAULT_PORT = 5000


class AgentMCG:
    
    def introduction(self) -> str:
        return pt.introduction
    
    def __init__(self, llm_url: str = None, model: str = "claude-sonnet-4", stream: bool = False):
        if llm_url is None:
            llm_url = f"http://localhost:{DEFAULT_PORT}/solu"
        logger.debug(f"Creating {self.__class__.__name__}")
        self.llm = KiroLLM(
            base_url=llm_url,
            model=model,
            timeout=120,
            stream=stream,
        )
        logger.info(f"Kiro LLM initialized with URL: {llm_url}, model: {model or 'default'}, stream: {stream}")
    
    def _build_prompt(self, question: str, chat_history: List[Dict], is_coding: bool) -> str:
        recent_history = chat_history[-4:] if len(chat_history) > 4 else chat_history
        chat_history_text = format_history_text(recent_history)

        if is_coding:
            templates_markdown = format_templates_to_markdown(ct.ALL_TEMPLATES)
            context_markdown = f"{templates_markdown}\n\n"
            markdown_req = "\n\nUse markdown format with code blocks."
            
            prompt = pt.generate_code_prompt.format(
                moshell_grammar=mg.get_syntax_guide(),
                context=context_markdown,
                chat_history=chat_history_text,
                question=question + markdown_req,
                token_percentage="{token_percentage}"
            )
        else:
            prompt = pt.general_qa_prompt.format(
                chat_history=chat_history_text,
                question=question
            )
    
        token_info = calculate_token_percentage(prompt)
        token_text = format_token_info(token_info)
        
        prompt = prompt.replace("{token_percentage}", token_text)
        
        return prompt

    def run(self, question: str, chat_history: List[Dict] = None):
        if chat_history is None:
            chat_history = []

        if self.llm.stream:
            return self._run_stream(question, chat_history)

        try:
            is_coding = is_moshell_coding_question(question)
            logger.debug(f"Question type: {'coding' if is_coding else 'general'}")
            
            prompt = self._build_prompt(question, chat_history, is_coding)
            logger.info(f"Sending prompt to Kiro CLI: {question[:100]}...")
            start_time = time.time()
            raw_answer = self.llm.invoke(prompt)
            elapsed = time.time() - start_time
            logger.info(f"LLM response received in {elapsed:.2f}s")
            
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
    
    def _run_stream(self, question: str, chat_history: List[Dict]):
        """Internal stream version"""
        try:
            is_coding = is_moshell_coding_question(question)
            logger.debug(f"Question type: {'coding' if is_coding else 'general'}")
            
            prompt = self._build_prompt(question, chat_history, is_coding)
            logger.info(f"Sending prompt to Kiro CLI (stream): {question[:100]}...")
            
            for chunk in self.llm._invoke_stream(prompt):
                yield chunk
                
        except Exception as e:
            logger.error(f"Error in agent run_stream: {e}", exc_info=True)
            yield f"Error: {str(e)}"
