# agents/scout_agent.py - Monitors sports news 24/7

import os
import requests
import asyncio
from datetime import datetime

class ScoutAgent:
    """
    Monitors breaking sports news
    Checks every 5 minutes for events
    """
    
    def __init__(self):
        self.news_api_key = os.getenv('NEWS_API_KEY')
        self.odds_api_key = os.getenv('THE_ODDS_API_KEY')
        self.events_found_today = 0
        self.last_check = None
        
        print("  ✓ Scout Agent initialized")
    
    async def monitor(self, orchestrator):
        """
        Continuous monitoring loop
        """
        print("🔍 Scout: Starting news monitoring...")
        
        while True:
            try:
                # Check for breaking news
                events = await self.check_breaking_news()
                
                if events:
                    print(f"📰 Scout: Found {len(events)} events")
                    for event in events:
                        orchestrator.add_event(event)
                        self.events_found_today += 1
                
                self.last_check = datetime.now()
                
                # Check every 5 minutes
                await asyncio.sleep(300)
                
            except Exception as e:
                print(f"⚠️  Scout error: {e}")
                await asyncio.sleep(300)
    
    async def check_breaking_news(self):
        """
        Checks NewsAPI for sports breaking news
        """
        try:
            response = requests.get(
                'https://newsapi.org/v2/everything',
                params={
                    'q': 'sports AND (breaking OR injury OR transfer OR record)',
                    'language': 'en',
                    'sortBy': 'publishedAt',
                    'pageSize': 5,
                    'apiKey': self.news_api_key
                },
                timeout=10
            )
            
            if response.status_code == 200:
                articles = response.json().get('articles', [])
                
                events = []
                for article in articles:
                    if self.is_worthy(article):
                        events.append({
                            'type': 'breaking_news',
                            'title': article['title'],
                            'description': article.get('description', ''),
                            'url': article['url'],
                            'source': article['source']['name'],
                            'published_at': article['publishedAt']
                        })
                
                return events
            
        except Exception as e:
            print(f"Scout API error: {e}")
        
        return []
    
    def is_worthy(self, article):
        """
        Quick filter for newsworthy content
        """
        title = article['title'].lower()
        
        # Keywords that indicate breaking news
        keywords = [
            'breaking', 'injured', 'signs', 'transfer',
            'record', 'suspended', 'messi', 'ronaldo',
            'world cup', 'nba', 'champions league'
        ]
        
        return any(kw in title for kw in keywords)