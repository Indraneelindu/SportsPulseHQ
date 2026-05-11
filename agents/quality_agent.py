# agents/quality_agent.py - AI quality reviewer

import os
import anthropic

class QualityAgent:
    """
    Reviews scripts before production
    Approves if score >= 6/10
    """
    
    def __init__(self):
        self.claude = anthropic.Anthropic(
            api_key=os.getenv('CLAUDE_API_KEY')
        )
        self.approved_today = 0
        self.rejected_today = 0
        
        print("  ✓ Quality Agent initialized")
    
    async def review(self, script):
        """
        Reviews script quality
        Returns: {approved: bool, score: int, feedback: str}
        """
        try:
            print(f"👁️  Quality: Reviewing script...")
            
            prompt = f"""You're a quality editor for YouTube Shorts. Score this script 0-10:

TITLE: {script['title']}
SCRIPT: {script['full_narration']}

SCORING:
1. HOOK (0-2): Stops scrolling?
2. ACCURACY (0-2): Facts verifiable?
3. ENGAGEMENT (0-2): Natural flow?
4. VALUE (0-2): More than news reading?
5. STRUCTURE (0-2): Clear pacing?

THRESHOLD:
- 6-10: APPROVE
- 0-5: REJECT

FORMAT:
SCORE: X/10
DECISION: APPROVE or REJECT
REASON: [One sentence]

Review NOW:"""
            
            response = self.claude.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=300,
                messages=[{"role": "user", "content": prompt}]
            )
            
            review_text = response.content[0].text
            result = self.parse_review(review_text)
            
            if result['approved']:
                self.approved_today += 1
                print(f"  ✅ APPROVED: {result['score']}/10 - {result['reason']}")
            else:
                self.rejected_today += 1
                print(f"  ❌ REJECTED: {result['score']}/10 - {result['reason']}")
            
            return result
            
        except Exception as e:
            print(f"❌ Quality error: {e}")
            return {'approved': False, 'score': 0, 'reason': f'Error: {e}'}
    
    def parse_review(self, text):
        """
        Parses AI review
        """
        score = 0
        decision = 'REJECT'
        reason = ''
        
        for line in text.split('\n'):
            if 'SCORE:' in line:
                try:
                    score = int(line.split('/')[0].split(':')[1].strip())
                except:
                    pass
            elif 'DECISION:' in line:
                if 'APPROVE' in line.upper():
                    decision = 'APPROVE'
            elif 'REASON:' in line:
                reason = line.split('REASON:')[1].strip()
        
        approved = (decision == 'APPROVE' and score >= 6)
        
        return {
            'approved': approved,
            'score': score,
            'reason': reason
        }