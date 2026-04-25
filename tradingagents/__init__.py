import os
from copy import deepcopy
from typing import Any, Dict, Iterable, Optional

os.environ.setdefault("PYTHONUTF8", "1")

from tradingagents.default_config import DEFAULT_CONFIG
from tradingagents.graph.trading_graph import TradingAgentsGraph


def create_trading_agents(
    *,
    config_overrides: Optional[Dict[str, Any]] = None,
    selected_analysts: Optional[Iterable[str]] = None,
    debug: bool = False,
    callbacks: Optional[list] = None,
) -> TradingAgentsGraph:
    """Create a ``TradingAgentsGraph`` instance with safe default config merging.

    Args:
        config_overrides: Optional config values that override ``DEFAULT_CONFIG``.
        selected_analysts: Optional analyst list. Defaults to framework defaults.
        debug: Whether to run the graph in debug mode.
        callbacks: Optional callback handlers passed to LLM clients.

    Returns:
        A configured ``TradingAgentsGraph`` instance.
    """

    config = deepcopy(DEFAULT_CONFIG)
    if config_overrides:
        config.update(config_overrides)

    graph_kwargs: Dict[str, Any] = {
        "debug": debug,
        "config": config,
        "callbacks": callbacks,
    }

    if selected_analysts is not None:
        graph_kwargs["selected_analysts"] = list(selected_analysts)

    return TradingAgentsGraph(**graph_kwargs)


__all__ = ["TradingAgentsGraph", "create_trading_agents", "DEFAULT_CONFIG"]
