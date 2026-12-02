"""مولّد تلقائياً — مكتبة langchain لـ APL.

سلاسل النماذج اللغوية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_FUNCS = {
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_اوتبوت_تول_بيندينج": "langchain.agents.structured_output.OutputToolBinding",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_اوتبوت_تول_بيندينج_بارس": "langchain.agents.structured_output.OutputToolBinding.parse",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_اوتبوت_تول_بيندينج_فروم_ستشيما_سبيك": "langchain.agents.structured_output.OutputToolBinding.from_schema_spec",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_اوتو_ستراتيجي": "langchain.agents.structured_output.AutoStrategy",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_بروفيدير_ستراتيجي": "langchain.agents.structured_output.ProviderStrategy",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_بروفيدير_ستراتيجي_إلى_موديل_كوارجس": "langchain.agents.structured_output.ProviderStrategy.to_model_kwargs",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_بروفيدير_ستراتيجي_بيندينج": "langchain.agents.structured_output.ProviderStrategyBinding",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_بروفيدير_ستراتيجي_بيندينج_بارس": "langchain.agents.structured_output.ProviderStrategyBinding.parse",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_بروفيدير_ستراتيجي_بيندينج_فروم_ستشيما_سبيك": "langchain.agents.structured_output.ProviderStrategyBinding.from_schema_spec",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_تول_ستراتيجي": "langchain.agents.structured_output.ToolStrategy",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_ستروكتوريد_اوتبوت_خطأ": "langchain.agents.structured_output.StructuredOutputError",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_ستروكتوريد_اوتبوت_فاليداتيون_خطأ": "langchain.agents.structured_output.StructuredOutputValidationError",
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_مولتيبل_ستروكتوريد_اوتبوتس_خطأ": "langchain.agents.structured_output.MultipleStructuredOutputsError",
    "لانج_تشين_اجينتس_فاكتوري_إنشاء_اجينت": "langchain.agents.factory.create_agent",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_حالة": "langchain.agents.middleware.types.AgentState",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار": "langchain.agents.middleware.types.AgentMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_ابيفور_اجينت": "langchain.agents.middleware.types.AgentMiddleware.abefore_agent",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_ابيفور_موديل": "langchain.agents.middleware.types.AgentMiddleware.abefore_model",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_افتير_اجينت": "langchain.agents.middleware.types.AgentMiddleware.aafter_agent",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_افتير_موديل": "langchain.agents.middleware.types.AgentMiddleware.aafter_model",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_اوراب_تول_استدعاء": "langchain.agents.middleware.types.AgentMiddleware.awrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.types.AgentMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_بعد_اجينت": "langchain.agents.middleware.types.AgentMiddleware.after_agent",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_بعد_موديل": "langchain.agents.middleware.types.AgentMiddleware.after_model",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_قبل_اجينت": "langchain.agents.middleware.types.AgentMiddleware.before_agent",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_قبل_موديل": "langchain.agents.middleware.types.AgentMiddleware.before_model",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_وراب_تول_استدعاء": "langchain.agents.middleware.types.AgentMiddleware.wrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اجينت_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.types.AgentMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_اوتبوت_اجينت_حالة": "langchain.agents.middleware.types.OutputAgentState",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_بعد_اجينت": "langchain.agents.middleware.types.after_agent",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_بعد_موديل": "langchain.agents.middleware.types.after_model",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_ديناميك_برومبت": "langchain.agents.middleware.types.dynamic_prompt",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_قبل_اجينت": "langchain.agents.middleware.types.before_agent",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_قبل_موديل": "langchain.agents.middleware.types.before_model",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_موديل_ريسبونس": "langchain.agents.middleware.types.ModelResponse",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_موديل_ريكويست": "langchain.agents.middleware.types.ModelRequest",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_موديل_ريكويست_وفيريد": "langchain.agents.middleware.types.ModelRequest.override",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_هوك_إعداد": "langchain.agents.middleware.types.hook_config",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_وراب_تول_استدعاء": "langchain.agents.middleware.types.wrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_وراب_موديل_استدعاء": "langchain.agents.middleware.types.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_وميت_فروم_ستشيما": "langchain.agents.middleware.types.OmitFromSchema",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_يكستينديد_موديل_ريسبونس": "langchain.agents.middleware.types.ExtendedModelResponse",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_ينبوت_اجينت_حالة": "langchain.agents.middleware.types.InputAgentState",
    "لانج_تشين_اجينتس_ميدليوار_اوتو_نمط_اوتو_نمط_ميدليوار": "langchain.agents.middleware.auto_mode.AutoModeMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_اوتو_نمط_اوتو_نمط_ميدليوار_اوراب_تول_استدعاء": "langchain.agents.middleware.auto_mode.AutoModeMiddleware.awrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_اوتو_نمط_اوتو_نمط_ميدليوار_وراب_تول_استدعاء": "langchain.agents.middleware.auto_mode.AutoModeMiddleware.wrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_بروفيدير_تول_سيرتش_بروفيدير_تول_سيرتش_ميدليوار": "langchain.agents.middleware.provider_tool_search.ProviderToolSearchMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_بروفيدير_تول_سيرتش_بروفيدير_تول_سيرتش_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.provider_tool_search.ProviderToolSearchMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_بروفيدير_تول_سيرتش_بروفيدير_تول_سيرتش_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.provider_tool_search.ProviderToolSearchMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_بي_PII_ميدليوار": "langchain.agents.middleware.pii.PIIMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_بي_PII_ميدليوار_ابيفور_موديل": "langchain.agents.middleware.pii.PIIMiddleware.abefore_model",
    "لانج_تشين_اجينتس_ميدليوار_بي_PII_ميدليوار_افتير_موديل": "langchain.agents.middleware.pii.PIIMiddleware.aafter_model",
    "لانج_تشين_اجينتس_ميدليوار_بي_PII_ميدليوار_بعد_موديل": "langchain.agents.middleware.pii.PIIMiddleware.after_model",
    "لانج_تشين_اجينتس_ميدليوار_بي_PII_ميدليوار_قبل_موديل": "langchain.agents.middleware.pii.PIIMiddleware.before_model",
    "لانج_تشين_اجينتس_ميدليوار_تودو_اكتب_تودوس_ينبوت": "langchain.agents.middleware.todo.WriteTodosInput",
    "لانج_تشين_اجينتس_ميدليوار_تودو_بلانينج_حالة": "langchain.agents.middleware.todo.PlanningState",
    "لانج_تشين_اجينتس_ميدليوار_تودو_تودو": "langchain.agents.middleware.todo.Todo",
    "لانج_تشين_اجينتس_ميدليوار_تودو_تودو_قائمة_ميدليوار": "langchain.agents.middleware.todo.TodoListMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_تودو_تودو_قائمة_ميدليوار_افتير_موديل": "langchain.agents.middleware.todo.TodoListMiddleware.aafter_model",
    "لانج_تشين_اجينتس_ميدليوار_تودو_تودو_قائمة_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.todo.TodoListMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_تودو_تودو_قائمة_ميدليوار_بعد_موديل": "langchain.agents.middleware.todo.TodoListMiddleware.after_model",
    "لانج_تشين_اجينتس_ميدليوار_تودو_تودو_قائمة_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.todo.TodoListMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_إعادة_محاولة_تول_إعادة_محاولة_ميدليوار": "langchain.agents.middleware.tool_retry.ToolRetryMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_تول_إعادة_محاولة_تول_إعادة_محاولة_ميدليوار_اوراب_تول_استدعاء": "langchain.agents.middleware.tool_retry.ToolRetryMiddleware.awrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_إعادة_محاولة_تول_إعادة_محاولة_ميدليوار_وراب_تول_استدعاء": "langchain.agents.middleware.tool_retry.ToolRetryMiddleware.wrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_استدعاء_حد_تول_استدعاء_حد_حالة": "langchain.agents.middleware.tool_call_limit.ToolCallLimitState",
    "لانج_تشين_اجينتس_ميدليوار_تول_استدعاء_حد_تول_استدعاء_حد_ميدليوار": "langchain.agents.middleware.tool_call_limit.ToolCallLimitMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_تول_استدعاء_حد_تول_استدعاء_حد_ميدليوار_افتير_موديل": "langchain.agents.middleware.tool_call_limit.ToolCallLimitMiddleware.aafter_model",
    "لانج_تشين_اجينتس_ميدليوار_تول_استدعاء_حد_تول_استدعاء_حد_ميدليوار_بعد_موديل": "langchain.agents.middleware.tool_call_limit.ToolCallLimitMiddleware.after_model",
    "لانج_تشين_اجينتس_ميدليوار_تول_استدعاء_حد_تول_استدعاء_حد_يكسيديد_خطأ": "langchain.agents.middleware.tool_call_limit.ToolCallLimitExceededError",
    "لانج_تشين_اجينتس_ميدليوار_تول_خطأ_تول_خطأ_ميدليوار": "langchain.agents.middleware.tool_error.ToolErrorMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_تول_خطأ_تول_خطأ_ميدليوار_اوراب_تول_استدعاء": "langchain.agents.middleware.tool_error.ToolErrorMiddleware.awrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_خطأ_تول_خطأ_ميدليوار_وراب_تول_استدعاء": "langchain.agents.middleware.tool_error.ToolErrorMiddleware.wrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_سيليكتيون_LLM_تول_سيليكتور_ميدليوار": "langchain.agents.middleware.tool_selection.LLMToolSelectorMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_تول_سيليكتيون_LLM_تول_سيليكتور_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.tool_selection.LLMToolSelectorMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_سيليكتيون_LLM_تول_سيليكتور_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.tool_selection.LLMToolSelectorMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_يمولاتور_LLM_تول_يمولاتور": "langchain.agents.middleware.tool_emulator.LLMToolEmulator",
    "لانج_تشين_اجينتس_ميدليوار_تول_يمولاتور_LLM_تول_يمولاتور_اوراب_تول_استدعاء": "langchain.agents.middleware.tool_emulator.LLMToolEmulator.awrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_تول_يمولاتور_LLM_تول_يمولاتور_وراب_تول_استدعاء": "langchain.agents.middleware.tool_emulator.LLMToolEmulator.wrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_سوماريزاتيون_تريجير_كلاوس": "langchain.agents.middleware.summarization.TriggerClause",
    "لانج_تشين_اجينتس_ميدليوار_سوماريزاتيون_سوماريزاتيون_ميدليوار": "langchain.agents.middleware.summarization.SummarizationMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_سوماريزاتيون_سوماريزاتيون_ميدليوار_ابيفور_موديل": "langchain.agents.middleware.summarization.SummarizationMiddleware.abefore_model",
    "لانج_تشين_اجينتس_ميدليوار_سوماريزاتيون_سوماريزاتيون_ميدليوار_قبل_موديل": "langchain.agents.middleware.summarization.SummarizationMiddleware.before_model",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_تول_حالة": "langchain.agents.middleware.shell_tool.ShellToolState",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_تول_ميدليوار": "langchain.agents.middleware.shell_tool.ShellToolMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_تول_ميدليوار_ابيفور_اجينت": "langchain.agents.middleware.shell_tool.ShellToolMiddleware.abefore_agent",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_تول_ميدليوار_افتير_اجينت": "langchain.agents.middleware.shell_tool.ShellToolMiddleware.aafter_agent",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_تول_ميدليوار_بعد_اجينت": "langchain.agents.middleware.shell_tool.ShellToolMiddleware.after_agent",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_تول_ميدليوار_قبل_اجينت": "langchain.agents.middleware.shell_tool.ShellToolMiddleware.before_agent",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_سيسيون": "langchain.agents.middleware.shell_tool.ShellSession",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_سيسيون_إيقاف": "langchain.agents.middleware.shell_tool.ShellSession.stop",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_سيسيون_بدء": "langchain.agents.middleware.shell_tool.ShellSession.start",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_سيسيون_ريستارت": "langchain.agents.middleware.shell_tool.ShellSession.restart",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_شيل_سيسيون_يكسيكوت": "langchain.agents.middleware.shell_tool.ShellSession.execute",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_كوماند_يكسيكوتيون_نتيجة": "langchain.agents.middleware.shell_tool.CommandExecutionResult",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_امسح_تول_وسيس_يديت": "langchain.agents.middleware.context_editing.ClearToolUsesEdit",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_امسح_تول_وسيس_يديت_ابلي": "langchain.agents.middleware.context_editing.ClearToolUsesEdit.apply",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_كونتيكست_يديت": "langchain.agents.middleware.context_editing.ContextEdit",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_كونتيكست_يديت_ابلي": "langchain.agents.middleware.context_editing.ContextEdit.apply",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_كونتيكست_يديتينج_ميدليوار": "langchain.agents.middleware.context_editing.ContextEditingMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_كونتيكست_يديتينج_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.context_editing.ContextEditingMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_كونتيكست_يديتينج_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.context_editing.ContextEditingMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_ملف_سيرتش_فيليسيستيم_ملف_سيرتش_ميدليوار": "langchain.agents.middleware.file_search.FilesystemFileSearchMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_موديل_إعادة_محاولة_موديل_إعادة_محاولة_ميدليوار": "langchain.agents.middleware.model_retry.ModelRetryMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_موديل_إعادة_محاولة_موديل_إعادة_محاولة_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.model_retry.ModelRetryMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_موديل_إعادة_محاولة_موديل_إعادة_محاولة_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.model_retry.ModelRetryMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_موديل_استدعاء_حد_حالة": "langchain.agents.middleware.model_call_limit.ModelCallLimitState",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_موديل_استدعاء_حد_ميدليوار": "langchain.agents.middleware.model_call_limit.ModelCallLimitMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_موديل_استدعاء_حد_ميدليوار_ابيفور_موديل": "langchain.agents.middleware.model_call_limit.ModelCallLimitMiddleware.abefore_model",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_موديل_استدعاء_حد_ميدليوار_افتير_موديل": "langchain.agents.middleware.model_call_limit.ModelCallLimitMiddleware.aafter_model",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_موديل_استدعاء_حد_ميدليوار_بعد_موديل": "langchain.agents.middleware.model_call_limit.ModelCallLimitMiddleware.after_model",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_موديل_استدعاء_حد_ميدليوار_قبل_موديل": "langchain.agents.middleware.model_call_limit.ModelCallLimitMiddleware.before_model",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_موديل_استدعاء_حد_يكسيديد_خطأ": "langchain.agents.middleware.model_call_limit.ModelCallLimitExceededError",
    "لانج_تشين_اجينتس_ميدليوار_موديل_راوتير_موديل_تشويك": "langchain.agents.middleware.model_router.ModelChoice",
    "لانج_تشين_اجينتس_ميدليوار_موديل_راوتير_موديل_راوتير_ميدليوار": "langchain.agents.middleware.model_router.ModelRouterMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_موديل_راوتير_موديل_راوتير_ميدليوار_ابيفور_اجينت": "langchain.agents.middleware.model_router.ModelRouterMiddleware.abefore_agent",
    "لانج_تشين_اجينتس_ميدليوار_موديل_راوتير_موديل_راوتير_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.model_router.ModelRouterMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_موديل_راوتير_موديل_راوتير_ميدليوار_قبل_اجينت": "langchain.agents.middleware.model_router.ModelRouterMiddleware.before_agent",
    "لانج_تشين_اجينتس_ميدليوار_موديل_راوتير_موديل_راوتير_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.model_router.ModelRouterMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_موديل_ريفوسال_موديل_ريفوسال_ميدليوار": "langchain.agents.middleware.model_refusal.ModelRefusalMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_موديل_ريفوسال_موديل_ريفوسال_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.model_refusal.ModelRefusalMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_موديل_ريفوسال_موديل_ريفوسال_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.model_refusal.ModelRefusalMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_موديل_فالباك_موديل_فالباك_ميدليوار": "langchain.agents.middleware.model_fallback.ModelFallbackMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_موديل_فالباك_موديل_فالباك_ميدليوار_اوراب_موديل_استدعاء": "langchain.agents.middleware.model_fallback.ModelFallbackMiddleware.awrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_موديل_فالباك_موديل_فالباك_ميدليوار_وراب_موديل_استدعاء": "langchain.agents.middleware.model_fallback.ModelFallbackMiddleware.wrap_model_call",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_HITL_ريسبونس": "langchain.agents.middleware.human_in_the_loop.HITLResponse",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_HITL_ريكويست": "langchain.agents.middleware.human_in_the_loop.HITLRequest",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_ابروف_ديسيسيون": "langchain.agents.middleware.human_in_the_loop.ApproveDecision",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_اكتيون": "langchain.agents.middleware.human_in_the_loop.Action",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_اكتيون_ريكويست": "langchain.agents.middleware.human_in_the_loop.ActionRequest",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_تول_ابروفال_ريكويست": "langchain.agents.middleware.human_in_the_loop.ToolApprovalRequest",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_ريجيكت_ديسيسيون": "langchain.agents.middleware.human_in_the_loop.RejectDecision",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_ريسبوند_ديسيسيون": "langchain.agents.middleware.human_in_the_loop.RespondDecision",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_ريفيو_إعداد": "langchain.agents.middleware.human_in_the_loop.ReviewConfig",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_هومان_ين_ث_لوب_ميدليوار": "langchain.agents.middleware.human_in_the_loop.HumanInTheLoopMiddleware",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_هومان_ين_ث_لوب_ميدليوار_افتير_موديل": "langchain.agents.middleware.human_in_the_loop.HumanInTheLoopMiddleware.aafter_model",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_هومان_ين_ث_لوب_ميدليوار_اوراب_تول_استدعاء": "langchain.agents.middleware.human_in_the_loop.HumanInTheLoopMiddleware.awrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_هومان_ين_ث_لوب_ميدليوار_بعد_موديل": "langchain.agents.middleware.human_in_the_loop.HumanInTheLoopMiddleware.after_model",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_هومان_ين_ث_لوب_ميدليوار_وراب_تول_استدعاء": "langchain.agents.middleware.human_in_the_loop.HumanInTheLoopMiddleware.wrap_tool_call",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_يديت_ديسيسيون": "langchain.agents.middleware.human_in_the_loop.EditDecision",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_ينتيروبت_عند_إعداد": "langchain.agents.middleware.human_in_the_loop.InterruptOnConfig",
    "لانج_تشين_اجينتس_ميدليوار_ينتيرنال_استدعاء_ترانسفورمير_ينتيرنال_استدعاء_ترانسفورمير": "langchain.agents.middleware.internal_call_transformer.InternalCallTransformer",
    "لانج_تشين_اجينتس_ميدليوار_ينتيرنال_استدعاء_ترانسفورمير_ينتيرنال_استدعاء_ترانسفورمير_بروسيس": "langchain.agents.middleware.internal_call_transformer.InternalCallTransformer.process",
    "لانج_تشين_اجينتس_ميدليوار_ينتيرنال_استدعاء_ترانسفورمير_ينتيرنال_استدعاء_ترانسفورمير_ينيت": "langchain.agents.middleware.internal_call_transformer.InternalCallTransformer.init",
    "لانج_تشين_اجينتس_ميدليوار_ينتيرنال_استدعاء_ترانسفورمير_ينتيرنال_استدعاء_ميتاداتا": "langchain.agents.middleware.internal_call_transformer.internal_call_metadata",
    "لانج_تشين_تشات_موديلس_أساس_ينيت_تشات_موديل": "langchain.chat_models.base.init_chat_model",
    "لانج_تشين_يمبيدينجس_أساس_ينيت_يمبيدينجس": "langchain.embeddings.base.init_embeddings",
}

LANGCHAIN_CONSTS = {
    "لانج_تشين_اجينتس_ستروكتوريد_اوتبوت_TYPE_تشيكينج": "langchain.agents.structured_output.TYPE_CHECKING",
    "لانج_تشين_اجينتس_فاكتوري_END": "langchain.agents.factory.END",
    "لانج_تشين_اجينتس_فاكتوري_START": "langchain.agents.factory.START",
    "لانج_تشين_اجينتس_فاكتوري_TYPE_تشيكينج": "langchain.agents.factory.TYPE_CHECKING",
    "لانج_تشين_اجينتس_فاكتوري_احذف_ALL_ميساجيس": "langchain.agents.factory.REMOVE_ALL_MESSAGES",
    "لانج_تشين_اجينتس_فاكتوري_ديناميك_TOOL_ERROR_تيمبلات": "langchain.agents.factory.DYNAMIC_TOOL_ERROR_TEMPLATE",
    "لانج_تشين_اجينتس_فاكتوري_ستروكتوريد_اوتبوت_ERROR_تيمبلات": "langchain.agents.factory.STRUCTURED_OUTPUT_ERROR_TEMPLATE",
    "لانج_تشين_اجينتس_ميدليوار_أنواع_TYPE_تشيكينج": "langchain.agents.middleware.types.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_اوتو_نمط_TYPE_تشيكينج": "langchain.agents.middleware.auto_mode.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_بروفيدير_تول_سيرتش_TYPE_تشيكينج": "langchain.agents.middleware.provider_tool_search.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_بي_TYPE_تشيكينج": "langchain.agents.middleware.pii.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_تودو_WRITE_TODOS_TOOL_ديسكريبتيون": "langchain.agents.middleware.todo.WRITE_TODOS_TOOL_DESCRIPTION",
    "لانج_تشين_اجينتس_ميدليوار_تودو_WRITE_TODOS_سيستيم_برومبت": "langchain.agents.middleware.todo.WRITE_TODOS_SYSTEM_PROMPT",
    "لانج_تشين_اجينتس_ميدليوار_تول_إعادة_محاولة_TYPE_تشيكينج": "langchain.agents.middleware.tool_retry.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_تول_استدعاء_حد_TYPE_تشيكينج": "langchain.agents.middleware.tool_call_limit.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_تول_خطأ_TYPE_تشيكينج": "langchain.agents.middleware.tool_error.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_تول_سيليكتيون_TAG_نوستريم": "langchain.agents.middleware.tool_selection.TAG_NOSTREAM",
    "لانج_تشين_اجينتس_ميدليوار_تول_سيليكتيون_TYPE_تشيكينج": "langchain.agents.middleware.tool_selection.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_تول_سيليكتيون_افتراضي_سيستيم_برومبت": "langchain.agents.middleware.tool_selection.DEFAULT_SYSTEM_PROMPT",
    "لانج_تشين_اجينتس_ميدليوار_تول_يمولاتور_TAG_نوستريم": "langchain.agents.middleware.tool_emulator.TAG_NOSTREAM",
    "لانج_تشين_اجينتس_ميدليوار_تول_يمولاتور_TYPE_تشيكينج": "langchain.agents.middleware.tool_emulator.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_سوماريزاتيون_TAG_نوستريم": "langchain.agents.middleware.summarization.TAG_NOSTREAM",
    "لانج_تشين_اجينتس_ميدليوار_سوماريزاتيون_احذف_ALL_ميساجيس": "langchain.agents.middleware.summarization.REMOVE_ALL_MESSAGES",
    "لانج_تشين_اجينتس_ميدليوار_سوماريزاتيون_افتراضي_سوماري_برومبت": "langchain.agents.middleware.summarization.DEFAULT_SUMMARY_PROMPT",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_SHELL_TEMP_بريفيكس": "langchain.agents.middleware.shell_tool.SHELL_TEMP_PREFIX",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_SHELL_TOOL_NAME": "langchain.agents.middleware.shell_tool.SHELL_TOOL_NAME",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_TYPE_تشيكينج": "langchain.agents.middleware.shell_tool.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_شيل_تول_افتراضي_TOOL_ديسكريبتيون": "langchain.agents.middleware.shell_tool.DEFAULT_TOOL_DESCRIPTION",
    "لانج_تشين_اجينتس_ميدليوار_كونتيكست_يديتينج_افتراضي_TOOL_بلاسيهولدير": "langchain.agents.middleware.context_editing.DEFAULT_TOOL_PLACEHOLDER",
    "لانج_تشين_اجينتس_ميدليوار_موديل_إعادة_محاولة_TYPE_تشيكينج": "langchain.agents.middleware.model_retry.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_موديل_استدعاء_حد_TYPE_تشيكينج": "langchain.agents.middleware.model_call_limit.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_موديل_راوتير_TYPE_تشيكينج": "langchain.agents.middleware.model_router.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_موديل_ريفوسال_TYPE_تشيكينج": "langchain.agents.middleware.model_refusal.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_موديل_فالباك_TYPE_تشيكينج": "langchain.agents.middleware.model_fallback.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_هومان_ين_ث_لوب_TYPE_تشيكينج": "langchain.agents.middleware.human_in_the_loop.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_ينتيرنال_استدعاء_ترانسفورمير_TYPE_تشيكينج": "langchain.agents.middleware.internal_call_transformer.TYPE_CHECKING",
    "لانج_تشين_اجينتس_ميدليوار_ينتيرنال_استدعاء_ترانسفورمير_ينتيرنال_CALL_ميتاداتا_KEY": "langchain.agents.middleware.internal_call_transformer.INTERNAL_CALL_METADATA_KEY",
    "لانج_تشين_تشات_موديلس_أساس_TYPE_تشيكينج": "langchain.chat_models.base.TYPE_CHECKING",
}

IMPORT_MODULES = ['langchain', 'langchain.agents.factory', 'langchain.agents.middleware.auto_mode', 'langchain.agents.middleware.context_editing', 'langchain.agents.middleware.file_search', 'langchain.agents.middleware.human_in_the_loop', 'langchain.agents.middleware.internal_call_transformer', 'langchain.agents.middleware.model_call_limit', 'langchain.agents.middleware.model_fallback', 'langchain.agents.middleware.model_refusal', 'langchain.agents.middleware.model_retry', 'langchain.agents.middleware.model_router', 'langchain.agents.middleware.pii', 'langchain.agents.middleware.provider_tool_search', 'langchain.agents.middleware.shell_tool', 'langchain.agents.middleware.summarization', 'langchain.agents.middleware.todo', 'langchain.agents.middleware.tool_call_limit', 'langchain.agents.middleware.tool_emulator', 'langchain.agents.middleware.tool_error', 'langchain.agents.middleware.tool_retry', 'langchain.agents.middleware.tool_selection', 'langchain.agents.middleware.types', 'langchain.agents.structured_output', 'langchain.chat_models.base', 'langchain.embeddings.base']
IMPORT_CHECK = r"(?<![\w.])(?:langchain)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_HELP = [
    "# langchain - سلاسل النماذج اللغوية",
]

_LANGCHAIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_CONSTS:
        return LANGCHAIN_CONSTS[word]
    if word in LANGCHAIN_FUNCS:
        return LANGCHAIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_TOKEN.sub(_langchain_replace, text)
