# core/orchestrator.py - Premium Orchestrator with Full Agent System

import asyncio
import os
from datetime import datetime
from collections import deque
import json

class PremiumOrchestrator:
    """
    Premium Tier 3 - Full automation with all agents
    """
    
    def __init__(self):
        self.stats = {
            'videos_today': 0,
            'approved_today': 0,
            'rejected_today': 0,
            'costs_today': 0.00,
            'system_status': 'initializing'
        }
        
        self.event_queue = deque(maxlen=100)
        self.agents = {}
        
        print("✅ Premium Orchestrator initialized")
    
    async def run(self):
        """
        Main system loop
        """
        from agents import (
            ScoutAgent, WriterAgent, QualityAgent,
            ProducerAgent, PublisherAgent, MarketingAgent,
            AnalyticsAgent, StrategyAgent, FinancialAgent
        )
        
        # Initialize all agents
        print("\n🤖 Initializing all agents...")
        self.agents = {
            'scout': ScoutAgent(),
            'writer': WriterAgent(),
            'quality': QualityAgent(),
            'producer': ProducerAgent(),
            'publisher': PublisherAgent(),
            'marketing': MarketingAgent(),
            'analytics': AnalyticsAgent(),
            'strategy': StrategyAgent(),
            'financial': FinancialAgent()
        }
        
        self.stats['system_status'] = 'running'
        
        print("\n" + "="*60)
        print("🟢 ALL SYSTEMS OPERATIONAL")
        print("="*60)
        print()
        
        # Start monitoring
        tasks = [
            self.agents['scout'].monitor(self),
            self.process_pipeline()
        ]
        
        await asyncio.gather(*tasks)
    
    async def process_pipeline(self):
        """
        Main content creation pipeline
        """
        while True:
            try:
                if len(self.event_queue) > 0:
                    event = self.event_queue.popleft()
                    
                    print(f"\n{'='*60}")
                    print(f"📢 Processing: {event['title'][:50]}...")
                    print(f"{'='*60}\n")
                    
                    # Check budget
                    if not self.agents['financial'].check_budget():
                        print("⚠️  Daily budget reached - pausing")
                        await asyncio.sleep(3600)
                        continue
                    
                    # Step 1: Writer creates script
                    script = await self.agents['writer'].create_script(event)
                    if not script:
                        continue
                    
                    self.agents['financial'].add_cost(0.15)  # Script cost
                    
                    # Step 2: Quality review
                    review = await self.agents['quality'].review(script)
                    self.agents['financial'].add_cost(0.10)  # Review cost
                    
                    if not review['approved']:
                        self.stats['rejected_today'] += 1
                        continue
                    
                    self.stats['approved_today'] += 1
                    
                    # Step 3: Producer creates video
                    video = await self.agents['producer'].create_video(script)
                    if not video:
                        continue
                    
                    self.agents['financial'].add_cost(0.50)  # Production cost
                    
                    # Step 4: Publish
                    result = await self.agents['publisher'].publish(video)
                    
                    if result['success']:
                        self.stats['videos_today'] += 1
                        print(f"\n✅ VIDEO COMPLETE: {video['title']}")
                        print(f"   Total today: {self.stats['videos_today']}")
                        print(f"   Costs today: ${self.stats['costs_today']:.2f}\n")
                        
                        # Step 5: Marketing
                        await self.agents['marketing'].promote(video)
                    
                    # Save state
                    self.save_state()
                
                await asyncio.sleep(60)  # Check queue every minute
                
            except Exception as e:
                print(f"❌ Pipeline error: {e}")
                await asyncio.sleep(300)
    
    def add_event(self, event):
        """
        Adds event to processing queue
        """
        self.event_queue.append(event)
    
    def save_state(self):
        """Save state"""
        state = {
            'stats': self.stats,
            'timestamp': datetime.now().isoformat()
        }
        with open('state.json', 'w') as f:
            json.dump(state, f, indent=2)
    
    def load_state(self):
        """Load state"""
        if os.path.exists('state.json'):
            try:
                with open('state.json', 'r') as f:
                    state = json.load(f)
                    self.stats = state.get('stats', self.stats)
            except:
                pass