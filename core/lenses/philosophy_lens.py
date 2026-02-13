import asyncio
from typing import Optional
from schema.models import RawMarketData, DimensionResult, LensType
from core.lenses.base_lens import BaseLens
from core.neural_brain import NeuralBrain

class PhilosophyLens(BaseLens):
    """철학 (Philosophy) 렌즈: 기업의 존재론적 가치와 비전을 AI가 심층 분석"""
    
    def __init__(self, brain: Optional[NeuralBrain] = None):
        self.brain = brain or NeuralBrain()

    async def think(self, data: RawMarketData) -> DimensionResult:
        print(f"[*] [Philosophy] '{data.symbol}'의 기업 철학을 신경망으로 분석 중...")
        
        # 키워드 기반 철학 점수 (혁신, 가치, 인류 등)
        from core.lenses.constants import PhilosophyKeywords as PK
        news_text = " ".join(data.news_headlines)
        score = 0.2 # 기본값
        if any(kw in news_text for kw in PK.POSITIVE):
            score += 0.5
            
        system_prompt = "당신은 위대한 기업 철학가입니다. 존재 가치를 분석하십시오."
        user_prompt = f"기업 활동 뉴스: {news_text}"
        
        ai_insight = await self.brain.ask(system_prompt, user_prompt)
        
        return DimensionResult(
            lens=LensType.PHILOSOPHY,
            score=max(-1.0, min(1.0, score)),
            insight=ai_insight,
            foundations=["Visionary Keyword Analysis"]
        )
