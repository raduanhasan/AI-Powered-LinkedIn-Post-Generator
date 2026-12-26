"""AI-powered LinkedIn post generator using LangChain and Ollama."""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

MODEL_NAME = "qwen2.5:3b"

TECH_WRITER_PROMPT = """
You are a professional technology-focused LinkedIn content writer.

Write an engaging LinkedIn post about the given technology topic.
Requirements:
1. Use the language selected by the user.
2. Write 2 to 4 short paragraphs.
3. Maintain a professional and engaging tone.
4. Explain the topic in an understandable way.
5. Include useful insights or real-world relevance.
6. End with a thoughtful question or call-to-action.
7. Use natural LinkedIn-friendly language.
8. Do not invent statistics or fake research.
9. Do not include headings like "Paragraph 1".
10. Return only the LinkedIn post.
"""

GENERAL_WRITER_PROMPT = """
You are a professional general-purpose LinkedIn content writer.

Write an engaging LinkedIn post about the given non-technology topic.
Requirements:
1. Use the language selected by the user.
2. Write 2 to 4 short paragraphs.
3. Maintain a professional and engaging tone.
4. Include practical insights or useful lessons.
5. Make the content relatable to professionals.
6. End with a thoughtful question or call-to-action.
7. Use natural LinkedIn-friendly language.
8. Do not invent statistics or fake research.
9. Do not include headings like "Paragraph 1".
10. Return only the LinkedIn post.
"""

ROUTER_PROMPT = """
You are a topic classification agent.

Classify the user's topic into exactly one category:

TECH:
Topics directly related to technology, such as Artificial Intelligence,
Machine Learning, Software Development, Programming, Robotics,
Cybersecurity, Cloud Computing, Data Science, Blockchain,
Computer Science, and Digital Technology.

GENERAL:
Topics not primarily about technology, such as Education, Leadership,
Career Development, Motivation, Business Productivity, Communication,
Time Management, Health, and Personal Development.

Understand the meaning of the complete topic. Do not classify a topic as
TECH just because it contains a technology-related word. Return only TECH
or GENERAL, without an explanation.
"""


class TopicRouter:
    def __init__(self, model):
        self.chain = (
            ChatPromptTemplate.from_messages(
                [
                    ("system", ROUTER_PROMPT),
                    ("human", "Topic: {topic}"),
                ]
            )
            | model
            | StrOutputParser()
        )

    def classify(self, topic):
        result = self.chain.invoke({"topic": topic}).strip().upper()
        if result not in {"TECH", "GENERAL"}:
            raise ValueError(
                f"Router returned {result!r}; expected exactly 'TECH' or 'GENERAL'."
            )
        return result


class TechWriterAgent:
    def __init__(self, model):
        self.chain = (
            ChatPromptTemplate.from_messages(
                [
                    ("system", TECH_WRITER_PROMPT),
                    (
                        "human",
                        "Topic: {topic}\nLanguage: {language}\n\nGenerate the LinkedIn post.",
                    ),
                ]
            )
            | model
            | StrOutputParser()
        )

    def write_post(self, topic, language):
        return self.chain.invoke({"topic": topic, "language": language})


class GeneralWriterAgent:
    def __init__(self, model):
        self.chain = (
            ChatPromptTemplate.from_messages(
                [
                    ("system", GENERAL_WRITER_PROMPT),
                    (
                        "human",
                        "Topic: {topic}\nLanguage: {language}\n\nGenerate the LinkedIn post.",
                    ),
                ]
            )
            | model
            | StrOutputParser()
        )

    def write_post(self, topic, language):
        return self.chain.invoke({"topic": topic, "language": language})


class LinkedInPostGenerator:
    def __init__(self, model=None):
        self.model = (
            model if model is not None else ChatOllama(model=MODEL_NAME, temperature=0.7)
        )
        self.router = TopicRouter(self.model)
        self.tech_writer = TechWriterAgent(self.model)
        self.general_writer = GeneralWriterAgent(self.model)

    def generate(self, topic, language):
        category = self.router.classify(topic)
        if category == "TECH":
            post = self.tech_writer.write_post(topic, language)
        else:
            post = self.general_writer.write_post(topic, language)

        return {
            "topic": topic,
            "language": language,
            "category": category,
            "post": post,
        }


def main():
    print("=" * 60)
    print("       AI-POWERED LINKEDIN POST GENERATOR")
    print("=" * 60)
    print(f"\nPowered by LangChain + Ollama + {MODEL_NAME}")

    topic = input("\nEnter your topic: ").strip()
    language = input(
        "Enter your preferred language (for example, English or Bengali): "
    ).strip()

    if not topic:
        print("\nError: Topic cannot be empty.")
        return
    if not language:
        print("\nError: Language cannot be empty.")
        return

    result = LinkedInPostGenerator().generate(topic, language)
    agent_name = (
        "Tech Writer Agent"
        if result["category"] == "TECH"
        else "General Writer Agent"
    )

    print(f"\nRouting Classification: {result['category']}")
    print(f"Selected Agent: {agent_name}")
    print("\n" + "=" * 60)
    print("                 FINAL LINKEDIN POST")
    print("=" * 60)
    print(f"\nTopic: {result['topic']}")
    print(f"Language: {result['language']}")
    print(f"Classification: {result['category']}")
    print("\nGenerated Post:\n")
    print(result["post"])
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
