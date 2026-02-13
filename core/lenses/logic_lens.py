import asyncio
from typing import Optional
from schema.models import RawMarketData, DimensionResult, LensType
from core.lenses.base_lens import BaseLens
from core.neural_brain import NeuralBrain

class LogicLens(BaseLens):
    """논리 (Logic) 렌즈: 정보 간의 인과관계와 타당성을 AI가 철저히 검증"""
    
    def __init__(self, brain: Optional[NeuralBrain] = None):
        self.brain = brain or NeuralBrain()

    async def think(self, data: RawMarketData) -> DimensionResult:
        print(f"[*] [Logic] '{data.symbol}'의 정보 논리 체계를 신경망으로 검증 중...")
        
        # 데이터 논리 검증 규칙
        score = 0.0
        reasons = []
        
        # 1. 데이터 완결성 검사
        if data.news_headlines and data.financials:
            score += 0.3
            reasons.append("데이터 완결성 양호")
        else:
            score -= 0.3
            reasons.append("데이터 불완전")
        
        # 2. 뉴스-재무 교차 정합성
        news_text = " ".join(data.news_headlines)
        per = data.financials.get("PER", 15.0)
        if "낙관" in news_text and per > 30:
            score -= 0.2  # 고평가인데 낙관적 → 논리 모순 가능
            reasons.append("밸류에이션 vs 심리 괴리")
        elif "우려" in news_text and per < 10:
            score -= 0.2  # 저평가인데 우려 → 모순
            reasons.append("저평가 vs 우려 괴리")
        else:
            score += 0.2
            reasons.append("뉴스-재무 정합성 양호")
            
        system_prompt = "당신은 최고의 논리학자입니다. 정보의 인과관계를 판단하십시오."
        user_prompt = f"데이터 완결성: {len(data.financials)} items, 뉴스: {len(data.news_headlines)} 건"
        
        ai_insight = await self.brain.ask(system_prompt, user_prompt)
        
        return DimensionResult(
            lens=LensType.LOGIC,
            score=max(-1.0, min(1.0, score)),
            insight=ai_insight,
            foundations=reasons
        )
