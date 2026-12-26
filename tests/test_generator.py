import unittest
from unittest.mock import Mock

from langchain_ollama import ChatOllama

from main import LinkedInPostGenerator, TopicRouter


class TopicRouterTests(unittest.TestCase):
    def setUp(self):
        self.router = TopicRouter(ChatOllama(model="qwen2.5:3b"))
        self.router.chain = Mock()

    def test_accepts_valid_category(self):
        self.router.chain.invoke.return_value = " tech \n"

        self.assertEqual(self.router.classify("AI in healthcare"), "TECH")

    def test_rejects_unexpected_category_instead_of_defaulting(self):
        self.router.chain.invoke.return_value = "This is probably technology."

        with self.assertRaisesRegex(ValueError, "expected exactly"):
            self.router.classify("AI in healthcare")


class GeneratorRoutingTests(unittest.TestCase):
    def test_uses_tech_writer_for_tech_category(self):
        generator = LinkedInPostGenerator.__new__(LinkedInPostGenerator)
        generator.router = Mock()
        generator.router.classify.return_value = "TECH"
        generator.tech_writer = Mock()
        generator.general_writer = Mock()
        generator.tech_writer.write_post.return_value = "Generated post"

        result = generator.generate("AI in healthcare", "English")

        generator.tech_writer.write_post.assert_called_once_with(
            "AI in healthcare", "English"
        )
        generator.general_writer.write_post.assert_not_called()
        self.assertEqual(result["category"], "TECH")
        self.assertEqual(result["post"], "Generated post")

    def test_uses_general_writer_for_general_category(self):
        generator = LinkedInPostGenerator.__new__(LinkedInPostGenerator)
        generator.router = Mock()
        generator.router.classify.return_value = "GENERAL"
        generator.tech_writer = Mock()
        generator.general_writer = Mock()
        generator.general_writer.write_post.return_value = "Generated post"

        result = generator.generate("Time management", "English")

        generator.general_writer.write_post.assert_called_once_with(
            "Time management", "English"
        )
        generator.tech_writer.write_post.assert_not_called()
        self.assertEqual(result["category"], "GENERAL")
        self.assertEqual(result["post"], "Generated post")


if __name__ == "__main__":
    unittest.main()
