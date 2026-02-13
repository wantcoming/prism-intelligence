from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from enum import Enum

class LensType(str, Enum):
    PHILOSOPHY = "philosophy"
    LOGIC = "logic"
    MATHEMATICS = "mathematics"
    LANGUAGE = "language"
    EVOLUTION = "evolution"
    ANALYSIS = "analysis"

class RawMarketData(BaseModel):
    """수집된 원천 데이터 규격 (White Light)"""
    symbol: str
    price: float
    news_headlines: List[str] = []
    financials: Dict[str, float] = {}
    timestamp: str

class DimensionResult(BaseModel):
    """각 렌즈(차원)별 분석 결과"""
    lens: LensType
    score: float = Field(..., ge=-1.0, le=1.0) # -1(매우 부정) ~ 1(매우 긍정)
    confidence: float = Field(0.5, ge=0.0, le=1.0) # 0.0 ~ 1.0 (사고의 신뢰도)
    insight: str
    foundations: List[str] = [] # 분석의 근거가 되는 논리/데이터

class ThoughtSpectrum(BaseModel):
    """6대 차원이 통합된 사고 스펙트럼"""
    symbol: str
    dimensions: Dict[LensType, DimensionResult]
    dynamic_weights: Dict[LensType, float] = {} # AI가 판단한 동적 가중치
    final_insight: Optional[str] = None
    composite_score: Optional[float] = None
    overall_confidence: float = 0.0

class PrismReport(BaseModel):
    """사용자에게 전달될 최종 통찰 리포트"""
    symbol: str
    summary: str
    detailed_thoughts: ThoughtSpectrum
    recommendation: str
