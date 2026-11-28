"""Computer Use Agent (CUA) graph for LangGraph 1.x.

Vendored from `langgraph-cua` 0.0.1 (MIT, Copyright (c) 2025 LangChain, Inc. -- see
./LICENSE) and ported to LangGraph / LangChain 1.x. The upstream package is unmaintained
and pins `langgraph<0.4`, which keeps a vulnerable `langgraph-sdk` in the dependency tree.

Port changes vs. upstream:
- `CUAState` uses plain optional fields (no TypedDict defaults / no-op Annotated metadata).
- `call_model` pins `output_version="v0"` and the Responses API on `ChatOpenAI`, so computer
  calls still arrive in `additional_kwargs["tool_outputs"]` (langchain-openai 1.x defaults
  to "responses/v1" content blocks).
- `take_computer_action` no longer returns `messages=None` when an action fails.
"""

from cua.graph import create_cua, graph
from cua.types import CUAState

__all__ = ["create_cua", "graph", "CUAState"]
