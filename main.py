# main.py - The Sports Pulse HQ - Complete System
# Version 1.0 - Premium Tier 3

import os
import asyncio
import sys
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("""
╔════════════════════════════════════════════════════╗
║                                                    ║
║         🏆 THE SPORTS PULSE HQ                     ║
║         Premium Automation System                  ║
║                                                    ║
╚════════════════════════════════════════════════════╝

Channel: @TheSportsPulseHQ
Target: 10-15 videos/day
Budget: $350/month

Initializing premium tier agents...
""")

# Verify Python version
if sys.version_info < (3, 10):
    print("❌ Error: Python 3.10 or higher required")
    print(f"   You have: Python {sys.version_info.major}.{sys.version_info.minor}")
    print("   Please upgrade Python")
    sys.exit(1)

# Import core system
try:
    from core.orchestrator import PremiumOrchestrator
    from agents import *  # Now this works!
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("\nMissing dependencies. Run:")
    print("pip install -r requirements.txt")
    sys.exit(1)

async def main():
    """
    Main entry point for premium system
    """
    print(f"📅 Date: {datetime.now().strftime('%B %d, %Y')}")
    print(f"⏰ Time: {datetime.now().strftime('%I:%M %p')}")
    print()
    
    # Verify all credentials
    print("🔐 Verifying credentials...")
    required_keys = [
        'CLAUDE_API_KEY',
        'ELEVENLABS_API_KEY',
        'NEWS_API_KEY',
        'PEXELS_API_KEY'
    ]
    
    missing = []
    for key in required_keys:
        if not os.getenv(key) or 'YOUR_' in os.getenv(key, ''):
            missing.append(key)
    
    if missing:
        print(f"❌ Missing API keys: {', '.join(missing)}")
        print("\nPlease update your .env file with real API keys.")
        return
    
    print("✅ All credentials verified!")
    print()
    
    # Initialize orchestrator
    print("🤖 Initializing Premium Tier System...")
    orchestrator = PremiumOrchestrator()
    
    # Start system
    print()
    print("=" * 60)
    print("🟢 SYSTEM ONLINE - Premium Tier 3 Active")
    print("=" * 60)
    print()
    print(f"📊 Dashboard: http://localhost:8501")
    print(f"💰 Daily Budget: ${os.getenv('DAILY_BUDGET', '12.00')}")
    print(f"🎯 Target: {os.getenv('TARGET_VIDEOS_PER_DAY', '10')} videos/day")
    print(f"⏱️  Your time: ~15 minutes/day")
    print()
    print("Press CTRL+C to stop")
    print()
    
    try:
        await orchestrator.run()
    except KeyboardInterrupt:
        print("\n\n⏸️  System paused by user")
        print("Saving state...")
        orchestrator.save_state()
        print("✅ Shutdown complete")
        print("\nTo restart: python main.py")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        print("\nPlease check:")
        print("1. All API keys in .env are correct")
        print("2. Python 3.10+ is installed")
        print("3. All dependencies installed (pip install -r requirements.txt)")