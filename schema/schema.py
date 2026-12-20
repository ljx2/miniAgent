# Memory(记忆) - 对话历史和上下文管理
class Message(BaseModel):
  role: str # "System", "user", "assistant", "tool"
  content: str | list[dict]
  thinking: str | None = None  #扩展思维内容
  tool_calls: list[ToolCall] |bNone = None