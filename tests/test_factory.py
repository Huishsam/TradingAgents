import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import tradingagents


class TradingAgentsFactoryTests(unittest.TestCase):
    def test_create_trading_agents_merges_overrides(self):
        with patch("tradingagents.TradingAgentsGraph") as graph_cls:
            tradingagents.create_trading_agents(
                config_overrides={"llm_provider": "google", "max_debate_rounds": 3},
                debug=True,
            )

        kwargs = graph_cls.call_args.kwargs
        self.assertTrue(kwargs["debug"])
        self.assertEqual(kwargs["config"]["llm_provider"], "google")
        self.assertEqual(kwargs["config"]["max_debate_rounds"], 3)
        self.assertEqual(tradingagents.DEFAULT_CONFIG["llm_provider"], "openai")

    def test_create_trading_agents_respects_selected_analysts(self):
        with patch("tradingagents.TradingAgentsGraph") as graph_cls:
            tradingagents.create_trading_agents(selected_analysts=("news", "market"))

        kwargs = graph_cls.call_args.kwargs
        self.assertEqual(kwargs["selected_analysts"], ["news", "market"])


if __name__ == "__main__":
    unittest.main()
