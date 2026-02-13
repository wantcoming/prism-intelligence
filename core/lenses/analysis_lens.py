import asyncio
from typing import Optional
from schema.models import RawMarketData, DimensionResult, LensType
from core.lenses.base_lens import BaseLens
from core.neural_brain import NeuralBrain

class AnalysisLens(BaseLens):
    """분석 (Analysis) 렌즈: 정밀한 데이터 분해와 구조적 분석을 AI와 함께 수행"""
    
    def __init__(self, brain: Optional[NeuralBrain] = None):
        self.brain = brain or NeuralBrain()

    async def think(self, data: RawMarketData) -> DimensionResult:
        print(f"[*] [Analysis] '{data.symbol}'의 구체적 지표를 신경망으로 해부 중...")
        
        # 로컬 지표 분석 (무료/고속)
        per = data.financials.get("PER", 15.0)
        roe = data.financials.get("ROE", 10.0)
        
        from core.lenses.constants import AnalysisThresholds as AT
        
        # 점수 산출 규칙
        score = 0.0
        score += AT.ROE_SCORE_GOOD if per < AT.PER_GOOD else -0.2
        score += AT.ROE_SCORE_GOOD if roe > AT.ROE_GOOD else AT.ROE_SCORE_BAD
        
        system_prompt = "당신은 수석 데이터 분석가입니다. 기업의 세부 지표를 분석하십시오."
        user_prompt = f"대상: {data.symbol}, PER: {per}, ROE: {roe}"
        
        # API 연결 시 진짜 AI가, 미연결 시 로컬 시뮬레이션이 처리
        ai_insight = await self.brain.ask(system_prompt, user_prompt)
        
        return DimensionResult(
            lens=LensType.ANALYSIS,
            score=max(-1.0, min(1.0, score)),
            insight=ai_insight,
            foundations=[f"PER: {per}", f"ROE: {roe}"]
        )
