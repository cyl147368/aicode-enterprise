import unittest


class ProviderTest(unittest.TestCase):
    def test_mock_provider_returns_deterministic_response(self):
        from aicode.providers.base import ChatMessage
        from aicode.providers.mock import MockProvider

        provider = MockProvider()
        response = provider.complete([ChatMessage(role="user", content="你好")])

        self.assertIn("MockProvider", response.content)
        self.assertEqual(response.provider, "mock")

    def test_provider_factory_creates_mock_without_external_dependency(self):
        from aicode.providers.factory import create_provider

        provider = create_provider("mock", model="mock-model")

        self.assertEqual(provider.name, "mock")
