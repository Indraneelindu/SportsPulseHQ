# agents/writer_agent.py - Generates scripts with Claude

import os
import anthropic
from datetime import datetime

class WriterAgent:
    """
    Uses Claude AI to write video scripts
    """
    
    def __init__(self):
        self.claude = anthropic.Anthropic(
            api_key=os.getenv('CLAUDE_API_KEY')
        )
        self.scripts_created = 0
        
        print("  ✓ Writer Agent initialized")
    
    async def create_script(self, event):
        """
        Creates a 60-second video script
        """
        try:
            print(f"✍️  Writer: Creating script for '{event['title'][:50]}...'")
            
            prompt = self.build_prompt(event)
            
            response = self.claude.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=2000,
                messages=[{
                    "role": "user",
                    "content": prompt
                }]
            )
            
            script_text = response.content[0].text
            script = self.parse_script(script_text, event)
            
            self.scripts_created += 1
            
            print(f"  ✓ Script created: '{script['title']}'")
            
            return script
            
        except Exception as e:
            print(f"❌ Writer error: {e}")
            return None
    
    def build_prompt(self, event):
        """
        Builds prompt for Claude based on event type
        """
        return f"""You're writing a YouTube Shorts script for "The Sports Pulse HQ" - a data-driven sports analysis channel.

BREAKING NEWS:
{event['title']}
{event.get('description', '')}

Create a 60-second script with this EXACT format:

TITLE: [YouTube title - under 60 chars, clickable but not clickbait]

HOOK (0-3 sec):
[Attention-grabbing opening - specific fact or bold statement]

MAIN (3-50 sec):
[Deliver the news with context and analysis - conversational tone]

CTA (50-60 sec):
[Call to action - ask question to drive comments]

THUMBNAIL_TEXT: [3-5 words for thumbnail]

REQUIREMENTS:
- Conversational, not formal
- Specific facts and numbers
- No speculation presented as fact
- 60 seconds when read aloud
- Mobile-first (Shorts format)

Write it NOW:"""
    
    def parse_script(self, text, event):
        """
        Parses Claude response into structured format
        """
        lines = text.split('\n')
        
        script = {
            'title': '',
            'hook': '',
            'main_content': '',
            'cta': '',
            'thumbnail_text': '',
            'full_narration': '',
            'event': event,
            'created_at': datetime.now().isoformat()
        }
        
        current_section = None
        
        for line in lines:
            line = line.strip()
            
            if line.startswith('TITLE:'):
                script['title'] = line.replace('TITLE:', '').strip()
            elif 'HOOK' in line.upper():
                current_section = 'hook'
            elif 'MAIN' in line.upper():
                current_section = 'main'
            elif 'CTA' in line.upper():
                current_section = 'cta'
            elif 'THUMBNAIL' in line.upper():
                script['thumbnail_text'] = line.split(':')[1].strip() if ':' in line else ''
            elif line and current_section:
                if current_section == 'hook':
                    script['hook'] += line + ' '
                elif current_section == 'main':
                    script['main_content'] += line + ' '
                elif current_section == 'cta':
                    script['cta'] += line + ' '
        
        # Build full narration
        script['full_narration'] = (
            script['hook'] + ' ' + 
            script['main_content'] + ' ' + 
            script['cta']
        ).strip()
        
        return script