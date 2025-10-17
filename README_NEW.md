# 🚀 Indian Stock Market Tracker - CrewAI Implementation

A multi-agent AI system built with CrewAI that tracks, analyzes, and summarizes the Indian stock market in real time using Gemini API and Perplexity for web search.

## 📋 Overview

This system uses **CrewAI's modern project structure** with 4 specialized AI agents working together to provide comprehensive Indian stock market intelligence:

- **Stock Data Agent**: Fetches live prices, trading volume, and market metrics from NSE/BSE
- **Market News Agent**: Gathers and analyzes news sentiment using Perplexity Sonar API
- **Analysis Agent**: Detects trends, identifies top performers, and analyzes market movements
- **Summary Agent**: Creates clear, actionable summaries and alerts

## 🏗️ Architecture

### Project Structure
```
indian-stock-tracker/
├── src/indian_stock_tracker/
│   ├── __init__.py
│   ├── main.py              # Main runner script
│   ├── crew.py              # CrewAI agents and tasks
│   └── config/
│       ├── agents.yaml      # Agent configurations
│       └── tasks.yaml       # Task definitions
├── pyproject.toml           # Project configuration
├── requirements.txt         # Dependencies
├── stock_tracker_new.py     # CLI interface
├── test_crew_structure.py   # Structure test
└── env_gemini.txt          # Environment template
```

## ⚙️ Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Keys

Choose your preferred LLM provider and create a `.env` file:

#### Option A: Groq API (Recommended - Fast & Free)
Copy `env_groq.txt` to `.env`:
```bash
OPENAI_API_KEY=your_groq_api_key_here
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL=llama-3.1-70b-versatile
PERPLEXITY_API_KEY=your_perplexity_api_key_here
```

#### Option B: Gemini API (Google)
Copy `env_gemini.txt` to `.env`:
```bash
GOOGLE_API_KEY=your_gemini_api_key_here
PERPLEXITY_API_KEY=your_perplexity_api_key_here
```

**API Key Sources:**
- **Groq API** (Recommended): Get from [Groq Console](https://console.groq.com/keys) - Fast, free tier available
- **Gemini API**: Get from [Google AI Studio](https://aistudio.google.com/app/apikey)
- **Perplexity API**: Get from [Perplexity Settings](https://www.perplexity.ai/settings/api)
- **Alpha Vantage**: Free API from [alphavantage.co](https://www.alphavantage.co/support/#api-key)
- **NewsAPI**: Get from [newsapi.org](https://newsapi.org/)

### 3. Run the System

#### Option A: CLI Interface
```bash
python stock_tracker_new.py
```

#### Option B: Direct Python
```bash
# General market overview
python -c "from src.indian_stock_tracker.main import run_general_analysis; run_general_analysis()"

# Specific analysis types
python -c "from src.indian_stock_tracker.main import run_specific_analysis; run_specific_analysis(analysis_type='gainers_losers')"
```

## 🤖 Agent Details

### 1. Stock Data Agent
- **Role**: Indian Stock Market Data Specialist
- **Tools**: Web scraping, API integration
- **Output**: Real-time prices, volume, 52-week ranges

### 2. Market News Agent
- **Role**: Indian Market News Analyst
- **Tools**: Perplexity Sonar API
- **Output**: News sentiment analysis, breaking news alerts

### 3. Analysis Agent
- **Role**: Market Trend Analyst
- **Tools**: Data analysis algorithms
- **Output**: Trend detection, top gainers/losers, market direction

### 4. Summary Agent
- **Role**: Market Intelligence Summarizer
- **Tools**: Report generation
- **Output**: Clear summaries, alerts, monitoring recommendations

## 📊 Usage Examples

### CLI Menu Options
1. **Top Gainers/Losers**: Shows top 5 NSE gainers and losers
2. **Specific Stock Analysis**: Analyze individual companies
3. **Market News**: Latest news and sentiment
4. **General Overview**: Complete market summary
5. **Custom Queries**: Flexible analysis requests

### Example Queries
- "Show me Infosys stock performance"
- "Latest news about Tata Motors"
- "Compare Reliance and TCS"
- "Market sentiment today"

## 🔧 Configuration Files

### agents.yaml
Defines agent roles, goals, and personalities:
```yaml
stock_data_agent:
  role: "Indian Stock Market Data Specialist"
  goal: "Fetch live stock prices and metrics"
  backstory: "Specialized financial data agent..."
```

### tasks.yaml
Defines tasks and expected outputs:
```yaml
stock_data_task:
  description: "Fetch current stock prices..."
  expected_output: "Structured summary of stock data..."
  agent: stock_data_agent
```

## 🛠️ Development

### Testing Structure
```bash
python test_crew_structure.py
```

### Adding New Agents
1. Add agent configuration to `config/agents.yaml`
2. Add task configuration to `config/tasks.yaml`
3. Implement agent method in `crew.py`
4. Update crew composition

### Custom Tools
Tools inherit from `BaseTool` and implement `_run()` method:
```python
class CustomTool(BaseTool):
    name: str = "Tool Name"
    description: str = "Tool description"

    def _run(self, input: str) -> str:
        # Implementation
        return result
```

## 📈 Features

- ✅ **Multi-Agent System**: 4 specialized AI agents
- ✅ **Real-time Data**: Live stock prices and news
- ✅ **Sentiment Analysis**: News sentiment classification
- ✅ **Trend Detection**: Market trend analysis
- ✅ **Gemini Integration**: Google's latest LLM
- ✅ **Perplexity Search**: Advanced web search capabilities
- ✅ **Modular Design**: Easy to extend and customize
- ✅ **CLI Interface**: User-friendly command line interface

## 🔒 Security & Compliance

- No financial advice provided
- Information for monitoring purposes only
- API keys stored securely in environment variables
- No user data collection or storage

## 🚀 Future Enhancements

- Real-time alerts via email/telegram
- Historical data analysis
- Technical indicators (RSI, MACD, etc.)
- Portfolio tracking
- Multi-language support
- Web dashboard interface

## 📞 Support

For issues or questions:
1. Check API key configuration
2. Verify internet connection
3. Test with `python test_crew_structure.py`
4. Check CrewAI documentation

---

**Built with CrewAI, Gemini API, and Perplexity** 🚀📈
