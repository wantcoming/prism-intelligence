import asyncio
from typing import Optional
from schema.models import RawMarketData, DimensionResult, LensType
from core.lenses.base_lens import BaseLens
from core.neural_brain import NeuralBrain

class MathLens(BaseLens):
    """수학 (Mathematics) 렌즈: 정량적 데이터와 확률적 통계를 AI 기반으로 재해석"""
    
    def __init__(self, brain: Optional[NeuralBrain] = None):
        self.brain = brain or NeuralBrain()

    async def think(self, data: RawMarketData) -> DimensionResult:
        print(f"[*] [Math] '{data.symbol}'의 수치적 확률을 신경망으로 계산 중...")
        
        # 수치적 안정성 평가 (PER / ROE 비율 등)
        per = data.financials.get("PER", 15.0)
        roe = data.financials.get("ROE", 1.0)
        peg = per / roe if roe != 0 else 99
        
        score = 0.0
        if peg < 1.0: score += 0.6 # 저평가 성장성
        elif peg < 2.0: score += 0.3
        else: score -= 0.2
            
        system_prompt = "당신은 응용 수학자입니다. 수치적 기대 수익을 분석하십시오."
        user_prompt = f"PER/ROE Ratio: {peg:.2f}"
        
        ai_insight = await self.brain.ask(system_prompt, user_prompt)
        
        return DimensionResult(
            lens=LensType.MATHEMATICS,
            score=max(-1.0, min(1.0, score)),
            insight=ai_insight,
            foundations=[f"PEG Ratio: {peg:.2f}"]
        )
