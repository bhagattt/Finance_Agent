#!/usr/bin/env python
"""
Indian Stock Market Tracker - Main Runner
CrewAI-powered system to track and analyze Indian stock market data
"""

import os
import sys
from pathlib import Path
from .crew import IndianStockTrackerCrew
from dotenv import load_dotenv

# Load environment variables from parent directory
env_path = Path(__file__).parent.parent / ".env"
if env_path.exists():
    load_dotenv(env_path)
else:
    load_dotenv()  # fallback to current directory

def check_api_keys():
    """Check if required API keys are set"""
    required_keys = ['GOOGLE_API_KEY', 'PERPLEXITY_API_KEY']  # GOOGLE_API_KEY is used for Gemini
    optional_keys = ['ALPHA_VANTAGE_API_KEY', 'NEWS_API_KEY']

    missing_required = []
    missing_optional = []

    for key in required_keys:
        if not os.getenv(key):
            missing_required.append(key)

    for key in optional_keys:
        if not os.getenv(key):
            missing_optional.append(key)

    if missing_required:
        print("❌ Missing required API keys:")
        for key in missing_required:
            print(f"   - {key}")
        print("\nPlease set these environment variables or add them to your .env file.")
        print("See env_gemini.txt for details.")
        return False

    if missing_optional:
        print("⚠️  Optional API keys missing (functionality will be limited):")
        for key in missing_optional:
            print(f"   - {key}")
        print("\nSystem will still work but with reduced capabilities.")

    return True

def run_general_analysis():
    """Run general market analysis"""
    print("🚀 Indian Stock Market Tracker")
    print("=" * 50)

    if not check_api_keys():
        sys.exit(1)

    try:
        print("🤖 Initializing CrewAI system...")
        crew_instance = IndianStockTrackerCrew()

        print("📊 Starting market analysis...")
        inputs = {
            'topic': 'Indian Stock Market Analysis',
            'focus': 'NSE and BSE indices, major companies'
        }

        result = crew_instance.crew().kickoff(inputs=inputs)

        print("\n✅ Analysis Complete!")
        print("=" * 50)
        print("📋 RESULTS:")
        print("=" * 50)
        print(result)
        print("=" * 50)

        return result

    except Exception as e:
        print(f"❌ Error running analysis: {e}")
        import traceback
        traceback.print_exc()
        return None

def run_specific_analysis(stocks=None, analysis_type="general"):
    """Run analysis for specific stocks or analysis type"""

    if not check_api_keys():
        sys.exit(1)

    try:
        print(f"🤖 Initializing CrewAI system for {analysis_type} analysis...")
        crew_instance = IndianStockTrackerCrew()

        # Customize inputs based on analysis type
        if analysis_type == "gainers_losers":
            inputs = {
                'topic': 'Top NSE/BSE Gainers and Losers Analysis',
                'focus': 'Identify and analyze top performing and underperforming stocks'
            }
        elif analysis_type == "news":
            inputs = {
                'topic': 'Latest Indian Stock Market News and Sentiment Analysis',
                'focus': 'Breaking news affecting Nifty, Sensex, and major companies'
            }
        elif analysis_type == "specific_stocks" and stocks:
            stock_list = ", ".join(stocks)
            inputs = {
                'topic': f'Analysis of {stock_list}',
                'focus': f'Detailed analysis of {stock_list} stocks including price, news, and trends'
            }
        else:
            inputs = {
                'topic': 'Indian Stock Market Overview',
                'focus': 'NSE and BSE indices, market trends, and key indicators'
            }

        result = crew_instance.crew().kickoff(inputs=inputs)

        print("\n✅ Analysis Complete!")
        print("=" * 50)
        print("📋 RESULTS:")
        print("=" * 50)
        print(result)
        print("=" * 50)

        return result

    except Exception as e:
        print(f"❌ Error running analysis: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    # Default: run general analysis
    if len(sys.argv) == 1:
        run_general_analysis()
    else:
        # Handle command line arguments
        analysis_type = sys.argv[1] if len(sys.argv) > 1 else "general"
        stocks = sys.argv[2:] if len(sys.argv) > 2 else None

        if analysis_type == "gainers":
            run_specific_analysis(analysis_type="gainers_losers")
        elif analysis_type == "news":
            run_specific_analysis(analysis_type="news")
        elif stocks:
            run_specific_analysis(stocks=stocks, analysis_type="specific_stocks")
        else:
            run_general_analysis()
