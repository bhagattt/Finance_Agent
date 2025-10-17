#!/usr/bin/env python3
"""
Indian Stock Market Tracker CLI - New CrewAI Structure
A CrewAI-powered system to track and analyze Indian stock market data
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add src to path so we can import the crew
sys.path.insert(0, str(Path(__file__).parent / "src"))

try:
    from indian_stock_tracker.main import run_general_analysis, run_specific_analysis, check_api_keys
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Make sure you're running this from the project root directory.")
    sys.exit(1)

# Load environment variables
env_path = Path(".env")
if env_path.exists():
    load_dotenv(env_path)
else:
    load_dotenv()

def display_menu():
    """Display the main menu options"""
    print("\n📈 Indian Stock Market Tracker (CrewAI)")
    print("=" * 50)
    print("Choose an option:")
    print("1. 📊 Show top 5 NSE gainers and losers today")
    print("2. 🔍 Analyze specific stock/company")
    print("3. 📰 Get latest market news")
    print("4. 📋 General market overview")
    print("5. ⚙️  Custom query")
    print("6. 🚪 Exit")
    print("=" * 50)

def get_user_choice():
    """Get user menu choice"""
    while True:
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            else:
                print("❌ Invalid choice. Please enter 1-6.")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            sys.exit(0)

def handle_gainers_losers():
    """Handle top gainers/losers query"""
    print("\n🔄 Fetching top 5 gainers and losers...")
    try:
        result = run_specific_analysis(analysis_type="gainers_losers")
        if result:
            print("\n✅ Analysis Complete!")
    except Exception as e:
        print(f"❌ Error: {e}")

def handle_specific_stock():
    """Handle specific stock analysis"""
    stocks = input("Enter stock symbol(s) or company name(s) (comma-separated): ").strip()
    if not stocks:
        print("❌ No stocks entered.")
        return

    stock_list = [s.strip() for s in stocks.split(',')]
    print(f"\n🔄 Analyzing stocks: {', '.join(stock_list)}")

    try:
        result = run_specific_analysis(stocks=stock_list, analysis_type="specific_stocks")
        if result:
            print("\n✅ Analysis Complete!")
    except Exception as e:
        print(f"❌ Error: {e}")

def handle_market_news():
    """Handle market news query"""
    print("\n🔄 Fetching latest market news...")
    try:
        result = run_specific_analysis(analysis_type="news")
        if result:
            print("\n✅ News Analysis Complete!")
    except Exception as e:
        print(f"❌ Error: {e}")

def handle_general_overview():
    """Handle general market overview"""
    print("\n🔄 Generating market overview...")
    try:
        result = run_general_analysis()
        if result:
            print("\n✅ Overview Complete!")
    except Exception as e:
        print(f"❌ Error: {e}")

def handle_custom_query():
    """Handle custom user query"""
    print("Enter your custom query about Indian stocks/markets:")
    print("Examples:")
    print("- 'Alert me if Infosys moves more than 2% in a day'")
    print("- 'Summarize news affecting Reliance Industries this week'")
    print("- 'Compare Tata Motors and Mahindra & Mahindra performance'")

    query = input("\nYour query: ").strip()
    if not query:
        print("❌ No query entered.")
        return

    print(f"\n🔄 Processing: {query}")
    # For now, we'll run a general analysis
    # In a more advanced version, we could parse the query and route to specific analysis
    try:
        result = run_general_analysis()
        if result:
            print("\n✅ Query Processed!")
    except Exception as e:
        print(f"❌ Error: {e}")

def main():
    """Main CLI function"""
    print("🚀 Starting Indian Stock Market Tracker (CrewAI)...")

    # Check API keys
    if not check_api_keys():
        sys.exit(1)

    # Main menu loop
    while True:
        display_menu()
        choice = get_user_choice()

        if choice == '1':
            handle_gainers_losers()
        elif choice == '2':
            handle_specific_stock()
        elif choice == '3':
            handle_market_news()
        elif choice == '4':
            handle_general_overview()
        elif choice == '5':
            handle_custom_query()
        elif choice == '6':
            print("\n👋 Thank you for using Indian Stock Market Tracker!")
            print("Happy investing! 📈")
            break

        # Pause before showing menu again
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
