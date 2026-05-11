# agents/producer_agent.py - Creates videos

import os
from elevenlabs import generate, save
from datetime import datetime

class ProducerAgent:
    """
    Creates videos from approved scripts
    Uses ElevenLabs for voice
    """
    
    def __init__(self):
        self.elevenlabs_key = os.getenv('ELEVENLABS_API_KEY')
        self.voice_id = os.getenv('ELEVENLABS_VOICE_ID')
        self.videos_created = 0
        
        print("  ✓ Producer Agent initialized")
    
    async def create_video(self, script):
        """
        Creates complete video package
        """
        try:
            print(f"🎬 Producer: Creating video...")
            
            # Step 1: Generate voiceover
            audio_file = await self.create_voiceover(script['full_narration'])
            
            if not audio_file:
                return None
            
            # Step 2: Create video metadata package
            video_package = {
                'audio_file': audio_file,
                'script': script,
                'title': script['title'],
                'description': self.generate_description(script),
                'tags': self.generate_tags(script),
                'thumbnail_text': script.get('thumbnail_text', script['title'][:30]),
                'created_at': datetime.now().isoformat()
            }
            
            self.videos_created += 1
            
            print(f"  ✓ Video package created")
            
            return video_package
            
        except Exception as e:
            print(f"❌ Producer error: {e}")
            return None
    
    async def create_voiceover(self, text):
        """
        Generates AI voice
        """
        try:
            print("  🎤 Generating voiceover...")
            
            audio = generate(
                text=text,
                voice=self.voice_id,
                api_key=self.elevenlabs_key,
                model="eleven_turbo_v2"
            )
            
            # Save audio file
            os.makedirs('output', exist_ok=True)
            filename = f"output/audio_{int(datetime.now().timestamp())}.mp3"
            
            save(audio, filename)
            
            print(f"  ✓ Voice saved: {filename}")
            return filename
            
        except Exception as e:
            print(f"  ❌ Voice error: {e}")
            return None
    
    def generate_description(self, script):
        """
        Creates YouTube description
        """
        return f"""{script['title']}

{script['main_content'][:200]}...

📊 Follow for daily sports analysis:
▶️ YouTube: @TheSportsPulseHQ
📸 Instagram: @TheSportsPulseHQ
🎵 TikTok: @TheSportsPulseHQ

#sports #analysis #news #{script.get('event', {}).get('type', 'sports')}"""
    
    def generate_tags(self, script):
        """
        Creates video tags
        """
        base_tags = [
            'sports', 'news', 'analysis', 'predictions',
            'The Sports Pulse HQ', 'sports pulse'
        ]
        
        # Extract keywords from title
        title_words = script['title'].lower().split()
        relevant = [w for w in title_words if len(w) > 4]
        
        return base_tags + relevant[:8]