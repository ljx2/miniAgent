class LLMClientBase(ABC):
  async def generate(
    self,
    message: list[Message],
    tools: list[Any] | None = None,
  ) -> LLMResponse:
  """生成LLM响应， 包含内容、思考过程和工具调用"""
  pass