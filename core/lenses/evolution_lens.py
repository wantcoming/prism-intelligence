import asyncio
from typing import Optional
from schema.models import RawMarketData, DimensionResult, LensType
from core.lenses.base_lens import BaseLens
from core.neural_brain import NeuralBrain

class EvolutionLens(BaseLens):
    """발전 (Evolution) 렌즈: 산업의 진화 맥락과 생태계 내 적응력을 AI가 분석"""
    
    def __init__(self, brain: Optional[NeuralBrain] = None):
        self.brain = brain or NeuralBrain()

    async def think(self, data: RawMarketData) -> DimensionResult:
        print(f"[*] [Evolution] '{data.symbol}'의 진화론적 위치를 신경망으로 추론 중...")
        
        # 산업 진화 점수 (시총 성장성 및 키워드)
        from core.lenses.constants import EvolutionConstants as EC
        mcap = data.financials.get("MarketCap", 0)
        news_text = " ".join(data.news_headlines)
        
        score = 0.3 # 기본 점수
        if mcap > EC.MCAP_PREDATOR: score += 0.2 # 거대 포식자
        if any(kw in news_text for kw in EC.GROWTH_KEYWORDS): score += 0.3
            
        system_prompt = "당신은 산업 진화 생물학자입니다. 기업의 생태적 적응력을 분석하십시오."
        user_prompt = f"MarketCap: {mcap}, 관련 동향: {news_text}"
        
        ai_insight = await self.brain.ask(system_prompt, user_prompt)
        
        return DimensionResult(
            lens=LensType.EVOLUTION,
            score=max(-1.0, min(1.0, score)),
            insight=ai_insight,
            foundations=[f"Ecosystem position analysis"]
        )
