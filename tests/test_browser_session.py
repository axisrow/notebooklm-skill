"""Offline regression tests for BrowserSession navigation."""
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
with patch.object(sys, "path", [str(SCRIPTS), *sys.path]), patch.dict(
    sys.modules, {"patchright.sync_api": Mock()}
):
    import browser_session


class BrowserSessionTests(unittest.TestCase):
    def setUp(self):
        self.context = Mock()
        self.page = self.context.new_page.return_value
        self.target = "https://notebook.google.com/notebook/example"
        stealth = patch.object(browser_session, "StealthUtils")
        stealth.start()
        self.addCleanup(stealth.stop)

    def test_redirect_closes_page_before_waiting_for_chat(self):
        for url in (
            "https://notebook.google.com/login?continue=/notebook/example",
            "https://accounts.google.com/ServiceLogin",
            "https://example.org/",
        ):
            with self.subTest(url=url):
                self.page.reset_mock()
                self.page.url = url
                with self.assertRaises(RuntimeError) as error:
                    browser_session.BrowserSession("test", self.context, self.target)
                self.assertEqual(
                    str(error.exception),
                    "Authentication required. Please run auth_manager.py setup first.",
                )
                self.page.wait_for_selector.assert_not_called()
                self.page.close.assert_called_once_with()

    def test_notebook_reaches_chat(self):
        for host in ("notebook.google.com", "notebooklm.google.com"):
            with self.subTest(host=host):
                self.page.reset_mock()
                self.page.url = f"https://{host}/notebook/example"
                browser_session.BrowserSession("test", self.context, self.target)
                self.page.wait_for_selector.assert_called_once()
                self.page.close.assert_not_called()

    def test_ask_uses_fallback_input_and_response(self):
        self.page.url = self.target
        self.page.wait_for_selector.side_effect = [TimeoutError(), None] * 2
        session = browser_session.BrowserSession("test", self.context, self.target)
        self.page.query_selector.return_value = None
        answer = Mock()
        answer.inner_text.return_value = "answer"
        self.page.query_selector_all.side_effect = (
            [[] for _ in browser_session.RESPONSE_SELECTORS] + [[], [answer]] * 3
        )
        with patch.object(browser_session.time, "sleep"):
            result = session.ask("question")
        self.assertEqual(result["answer"], "answer")
        session.stealth.human_type.assert_called_once_with(
            self.page, browser_session.QUERY_INPUT_SELECTORS[1], "question"
        )
        self.page.query_selector.assert_called_with(browser_session.THINKING_SELECTOR)
