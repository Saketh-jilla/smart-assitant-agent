# Smart Assistant Agent

An AI agent built with LangGraph that decides on its own which tool to use for each question.

## What it can do
- Calculator tool for math questions
- Weather tool for city weather
- Web search tool for latest information
- Multi-tool reasoning: one question can use two tools together
  Example: "What is 245 * 89 and weather in Hyderabad? Should I carry umbrella?"

## Tech Stack
- Python
- LangGraph (manual StateGraph with agent node and tool node)
- LangChain
- Groq LLM (openai/gpt-oss-20b)
- Streamlit for chat UI

## How to run
1. Clone this repo
2. Install packages: pip install -r requirements.txt
3. Create a .env file and add your key: GROQ_API_KEY=your_key_here
4. Run: streamlit run app.py

## What I learned
- ReAct pattern: Thought, Action, Observation, Answer
- Adding error handling in tools so the agent does not crash if search fails
- Cleaning LLM output before showing it in the UI
- Keeping API keys in .env and out of GitHub using .gitignore