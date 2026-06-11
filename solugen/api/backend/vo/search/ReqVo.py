from pydantic import Field
import typing as t

from backend.vo.BaseVo import BaseVo

class SearchSessionAddVo(BaseVo):
    eid: t.Optional[str] = Field(..., description="eid")

class SearchSessionListVo(BaseVo):
    eid: t.Optional[str] = Field(..., description="eid")

class SearchDelSessionVo(BaseVo):
    sessionId: int = Field(..., description="sessionId")

class SearchChatVo(BaseVo):
    eid: t.Optional[str] = Field(..., description="eid")
    agent: t.Optional[str] = Field(..., description="Agent")
    chatHistory: t.Optional[t.List[t.Dict[str, t.Any]]] = Field(..., description="Chat History")
    sessionId: t.Optional[int] = Field(None, description="Session ID")
    llm: t.Optional[str] = Field(None, description="llm")
    maxTokens: t.Optional[int] = Field(None, description="Max tokens for the selected LLM model")
    mkrMode: t.Optional[str] = Field(None, description="MKR Agent mode: Default or testConfigInquiry")

class SearchChatListVo(BaseVo):
    sessionId: t.Optional[int] = Field(..., description="sessionId")

class SearchAssociatedQuestionVo(BaseVo):
    question: t.Optional[str] = Field(..., description="question")
    agent: t.Optional[str] = Field(..., description="Agent")
    question_type: t.Optional[str] = Field(None, description="Association (deprecated, not used)")

class SearchFeedbackVo(BaseVo):
    chatId: t.Optional[int] = Field(..., description="chatId")
    rating: t.Optional[str] = Field(..., description="rating")
    comment: t.Optional[str] = Field(..., description="comment")

class UpdateChatAnswerVo(BaseVo):
    chatId: t.Optional[int] = Field(..., description="chatId")
    answer: t.Optional[str] = Field(..., description="answer content with metadata")

class UpdateSessionTitleVo(BaseVo):
    sessionId: t.Optional[int] = Field(..., description="sessionId")
    title: t.Optional[str] = Field(..., description="session title")

class FeedbackDuration(BaseVo):
    selectedDropdownValue: t.Optional[int] = Field(..., description="duration")

class Account(BaseVo):
    selectedDropdownValue: t.Optional[int] = Field(..., description="duration")

class AccountPendingApproval(BaseVo):
    idx: t.Optional[int] = Field(..., description="idx")
    selectedDropdownValue: t.Optional[int] = Field(..., description="duration")
    approver: t.Optional[str] = Field(..., description="approver")
    solu_group: t.Optional[str] = Field(..., description="solu_group to assign on approval")

class AccountId(BaseVo):
    idx: t.Optional[int] = Field(..., description="idx")
    selectedDropdownValue: t.Optional[int] = Field(..., description="duration")
    getApprovalData:t.Optional[bool] = Field(..., description="delete pending account or not")
    approver: t.Optional[str] = Field(..., description="approver")

class AddPromptVo(BaseVo):
    name: str = Field(..., description="prompt name")
    description: t.Optional[str] = Field(None, description="prompt description")
    eid: str = Field(..., description="user eid")
    public: bool = Field(..., description="is public")
    prompt: str = Field(..., description="prompt content")

class ListPromptVo(BaseVo):
    eid: t.Optional[str] = Field(None, description="user eid")

class DeletePromptVo(BaseVo):
    id: int = Field(..., description="prompt id")
    eid: str = Field(..., description="user eid")

class UpdatePromptVo(BaseVo):
    id: int = Field(..., description="prompt id")
    eid: str = Field(..., description="user eid")
    name: str = Field(..., description="prompt name")
    description: t.Optional[str] = Field(None, description="prompt description")
    public: bool = Field(..., description="is public")
    prompt: str = Field(..., description="prompt content")

class PromptChatVo(BaseVo):
    prompt_id: int = Field(..., description="prompt id")
    eid: str = Field(..., description="user eid")
    question: str = Field(..., description="user question")
    llm: str = Field(..., description="LLM model")
    chat_history: t.Optional[t.List[t.Dict[str, t.Any]]] = Field(default=[], description="Chat History")
    session_id: t.Optional[int] = Field(None, description="Session ID")

class ApprovePromptVo(BaseVo):
    id: int = Field(..., description="prompt id")
    eid: str = Field(..., description="user eid")

class RejectPromptVo(BaseVo):
    id: int = Field(..., description="prompt id")
    eid: str = Field(..., description="user eid")
