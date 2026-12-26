
# AI-Powered LinkedIn Post Generator

## Project Overview

The AI-Powered LinkedIn Post Generator is an AI agent application
built using Python, LangChain, and Ollama.

It generates professional LinkedIn posts based on a user-provided
topic and preferred language.

The system uses a conditional routing agent to classify topics
into TECH or GENERAL categories and hands the task to the
appropriate writer agent.

## Technologies Used

- Python
- LangChain
- Ollama
- Qwen 2.5 3B
- VS Code

## System Architecture

User Input
    |
    v
Topic Router Agent
    |
    v
Topic Classification
    |
    +--------------------+
    |                    |
   TECH                GENERAL
    |                    |
    v                    v
Tech Writer Agent   General Writer Agent
    |                    |
    +---------+----------+
              |
              v
       Final LinkedIn Post

## Agents

### 1. Topic Router Agent

Analyzes the topic and classifies it as:

- TECH
- GENERAL

### 2. Tech Writer Agent

Generates professional LinkedIn posts about technology-related
topics, including AI, machine learning, programming,
cybersecurity, and data science.

### 3. General Writer Agent

Generates professional LinkedIn posts about general topics,
including education, leadership, productivity, motivation,
and personal development.

## Conditional Routing Logic

If the router classifies a topic as TECH, the system transfers
the task to the Tech Writer Agent.

Otherwise, the task is transferred to the General Writer Agent.

## Post Requirements

- 2–4 short paragraphs
- Professional and engaging tone
- User-selected language
- Ends with a thoughtful question or call-to-action

## Installation

Install Python and Ollama.

Download the model:

    ollama pull qwen2.5:3b

Install Python dependencies:

    py -m pip install -r requirements.txt

## Run the Application

    py main.py

## Demo 1: TECH in English

Input:

Topic: AI in Healthcare
Language: English

Expected route:

TECH -> Tech Writer Agent

## Demo 2: GENERAL in Bengali

Input:

Topic: শিক্ষার্থীদের জীবনে সময় ব্যবস্থাপনার গুরুত্ব
Language: Bengali

Expected route:

GENERAL -> General Writer Agent

## Run Unit Tests

    py -m unittest discover -s tests -v

## Project Deliverables

- Python implementation
- Conditional routing
- Two specialized writer agents
- English TECH demonstration
- Bengali GENERAL demonstration
- README documentation
- Demo video

## Author
Md.Raduan Hasan
