class Tool:
  @property
  def name(self) -> str: ... #tool name

  @property
  def description(self) -> str: ... #工具描述

  @property
  def parameters(self) -> dict: ... #参数定义(JSON Schema)

  async def execute(self, **kwargs) -> ToolResult:
    """执行工具， 返回结果"""
    pass
