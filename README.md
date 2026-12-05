# 🍽️ AI Venue & Dining Researcher (LLM-Powered Recommendation Assistant)

An interactive conversational AI assistant built with **Python**, **OpenAI API (`gpt-4o-mini`)**, and **Gradio** that provides curated dining and venue recommendations. The application implements a **Sliding Window Memory** mechanism to maintain multi-turn conversational context while optimizing token consumption.

## ✨ Key Features

- **Structured Prompt Engineering:** Enforces strict domain rules (minimum 4 venue recommendations, estimated budget tiers, location details, and signature dish highlights) while preventing price hallucinations.
- **Sliding Window Context Management:** Dynamically retains the core `system` persona while keeping the latest $N$ conversational turns in memory to prevent context overflow and control API token costs.
- **Interactive Web UI:** Clean, responsive Turkish Markdown-supported interface powered by Gradio with localized action buttons and built-in prompt examples.
- **Secure Environment Configuration:** Uses `python-dotenv` to isolate sensitive API credentials from source code.

## 🛠️ Tech Stack

- **Language:** Python 3.9+
- **LLM Integration:** OpenAI Python SDK (`gpt-4o-mini`)
- **Frontend / UI:** Gradio
- **Environment Management:** `python-dotenv`

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/emin-bit-prog/ai-venue-researcher.git](https://github.com/emin-bit-prog/ai-venue-researcher.git)
cd ai-venue-researcher