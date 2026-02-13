import asyncio
from typing import Optional
from schema.models import RawMarketData, DimensionResult, LensType
from core.lenses.base_lens import BaseLens
from core.neural_brain import NeuralBrain

class LanguageLens(BaseLens):
    """언어 (Language) 렌즈: 텍스트의 뉘앙스와 시장 정서를 AI가 문맥적으로 분석"""
    
    def __init__(self, brain: Optional[NeuralBrain] = None):
        self.brain = brain or NeuralBrain()

    async def think(self, data: RawMarketData) -> DimensionResult:
        print(f"[*] [Language] '{data.symbol}'의 언어적 정서를 신경망으로 읽는 중...")
        
        # 뉴스 감성 분석 시뮬레이션
        from core.lenses.constants import LanguageKeywords as LK
        news_text = " ".join(data.news_headlines)
        
        pos_count = sum(1 for kw in LK.POSITIVE if kw in news_text)
        neg_count = sum(1 for kw in LK.NEGATIVE if kw in news_text)
        
        score = (pos_count - neg_count) * 0.3
            
        system_prompt = "당신은 언어학자입니다. 뉴스의 정서적 영향력을 분석하십시오."
        user_prompt = f"뉴스 텍스트 분석: {news_text}"
        
        ai_insight = await self.brain.ask(system_prompt, user_prompt)
        
        return DimensionResult(
            lens=LensType.LANGUAGE,
            score=max(-1.0, min(1.0, score)),
            insight=ai_insight,
            foundations=[f"Sentiment ratio: {pos_count}/{neg_count}"]
        )
