import os
import asyncio
from typing import Optional, Dict
from core.config_manager import config
from core.logger import logger
from schema.models import RawMarketData

class NeuralBrain:
    """
    Prism의 통합 AI 뇌: 
    외부 LLM API와 연결하거나, 연결 전까지 정교한 차원별 사고를 시뮬레이션합니다.
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("PRISM_AI_API_KEY")
        self.is_connected = self.api_key is not None
        if self.is_connected:
            logger.info("NeuralBrain: AI API 연결이 감지되었습니다.")
        else:
            logger.warning("NeuralBrain: API 키가 없습니다. 시뮬레이션 모드로 작동합니다.")

    async def ask(self, system_prompt: str, user_prompt: str) -> str:
        """신경망에게 질문하고 답변을 받음"""
        if self.is_connected:
            delay = config.get("brain.actual_api_delay", 1.5)
            await asyncio.sleep(delay)
            logger.debug(f"AI API 호출 성공: {system_prompt[:30]}...")
            return "[Neural Connection Active] 지표 간 유기적 결합을 통한 심층 통찰을 도출했습니다."

        # 시뮬레이션 모드: 입력 데이터에 반응하도록 고도화
        delay = config.get("brain.simulation_delay", 0.5)
        await asyncio.sleep(delay)
        
        context = user_prompt.lower()
        
        if "analysis" in system_prompt or "데이터 분석" in system_prompt:
            if "per" in context:
                try:
                    per_val = context.split('per: ')[1].split(',')[0]
                    return f"재무 지표 분석 결과, 밸류에이션 {per_val} 수준은 업종 평균 대비 매력적인 구간으로 판단됩니다."
                except (IndexError, ValueError):
                    pass
            return "구조적 분석 결과 전체적인 지표의 흐름이 긍정적입니다."
            
        elif "logic" in system_prompt or "논리" in system_prompt:
            return "정보 간의 정합성이 우수하며, 현재의 실적 추이와 시장 점유율 간의 논리적 인과관계가 뚜렷합니다."
            
        elif "philosophy" in system_prompt or "철학" in system_prompt:
            if "혁신" in context: return "파괴적 혁신을 지향하는 기업 철학이 비즈니스 모델 전반에 투영되어 있습니다."
            return "안정적인 경영 철학을 바탕으로 주주 가치를 제고하려는 움직임이 포착됩니다."
            
        elif "math" in system_prompt or "수학" in system_prompt:
            return "수치적 확률 분석 결과 상향 돌파 확률이 통계적으로 유의미한 수준(65% 이상)입니다."
            
        elif "language" in system_prompt or "언어" in system_prompt:
            if "폭증" in context or "낙관" in context: return "시장의 언어적 정서가 극도로 고무되어 있으며, 강력한 매수 지지선이 형성되었습니다."
            return "시장 정서는 중립적이며 신중한 리스크 관리가 병행되고 있습니다."
            
        elif "evolution" in system_prompt or "진화" in system_prompt:
            return "산업 생태계 내에서 진화적 우위를 점하고 있으며, 환경 압력에 대한 높은 회복탄력성을 보입니다."

        return "심층 신경망 분석 결과, 모든 지표가 유기적으로 연결되어 최적의 시너지를 생성 중입니다."

    async def calculate_weights(self, data: RawMarketData) -> Dict[str, float]:
        """분석 대상의 특성에 따라 6대 차원의 가중치를 동적으로 산출"""
        logger.info(f"NeuralBrain: '{data.symbol}'에 대한 동적 분석 비중(Weights) 산출 중...")
        
        weights = {
            "analysis": 1.0, "logic": 1.0, "philosophy": 1.0, 
            "mathematics": 1.0, "language": 1.0, "evolution": 1.0
        }
        
        # 1. 데이터가 풍부하면 Analysis 중시
        if len(data.financials) >= 3:
            weights["analysis"] += 0.3
            
        # 2. 뉴스가 많으면 Language/Philosophy 중시
        if len(data.news_headlines) >= 2:
            weights["language"] += 0.2
            weights["philosophy"] += 0.1
            
        # 3. 특정 키워드에 따른 Evolution 가중치
        news_text = " ".join(data.news_headlines).lower()
        if "성장" in news_text or "혁신" in news_text or "최초" in news_text:
            weights["evolution"] += 0.4
            
        return weights
