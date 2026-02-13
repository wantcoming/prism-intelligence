import asyncio
from typing import Dict, List
from schema.models import ThoughtSpectrum, RawMarketData, DimensionResult, LensType, PrismReport
from core.lenses.base_lens import BaseLens
from core.neural_brain import NeuralBrain
from core.config_manager import config
from core.logger import logger

class ThinkingEngine:
    """Prism의 중앙 사고 엔진: 6대 차원을 조율하고 결과 합성"""
    
    def __init__(self):
        self.lenses: List[BaseLens] = []
        self.brain = NeuralBrain()
        logger.info("ThinkingEngine: Prism 엔진 초기화 완료")

    def register_lens(self, lens: BaseLens):
        """사고 렌즈 등록"""
        self.lenses.append(lens)
        logger.debug(f"ThinkingEngine: 렌즈 등록됨")

    async def refract(self, raw_data: RawMarketData) -> ThoughtSpectrum:
        """데이터를 등록된 렌즈들을 통해 6대 차원으로 굴절시켜 분석"""
        logger.info(f"Refract: '{raw_data.symbol}'에 대한 6차원 분석 프로세스 가동")
        
        dimensions: Dict[LensType, DimensionResult] = {}
        
        # 병렬적으로 각 렌즈의 사고 수행
        try:
            tasks = [lens.think(raw_data) for lens in self.lenses]
            results = await asyncio.gather(*tasks)
        except Exception as e:
            logger.error(f"Refract 오류: 렌즈 분석 도중 예외 발생 - {e}")
            raise
        
        for result in results:
            dimensions[result.lens] = result
            
        # 아직 구현되지 않은 렌즈들에 대한 기본값 처리
        for lens_type in LensType:
            if lens_type not in dimensions:
                logger.warning(f"Refract: {lens_type} 렌즈가 누락되어 기본값으로 채웁니다.")
                dimensions[lens_type] = DimensionResult(
                    lens=lens_type,
                    score=0.0,
                    insight=f"{lens_type.value} 렌즈 분석 누락",
                    foundations=["대기 중"]
                )
        
        # Phase 7: AI 기반 동적 가중치 산출
        dynamic_weights = await self.brain.calculate_weights(raw_data)
        weights_mapped = {LensType(k): v for k, v in dynamic_weights.items()}
        
        # 신뢰도 정산 (기본값 0.7 시뮬레이션)
        overall_conf = sum(d.confidence for d in dimensions.values()) / len(dimensions) if dimensions else 0.0

        return ThoughtSpectrum(
            symbol=raw_data.symbol, 
            dimensions=dimensions, 
            dynamic_weights=weights_mapped,
            overall_confidence=overall_conf
        )

    def synthesize(self, spectrum: ThoughtSpectrum) -> PrismReport:
        """분산된 사고를 유기적으로 합성하여 최종 리포트 생성"""
        logger.info(f"Synthesize: '{spectrum.symbol}'의 사고 결과 합성 중")
        
        insights = []
        
        weighted_sum = 0.0
        weight_total = 0.0
        
        for lens_type, result in spectrum.dimensions.items():
            # Phase 7: 동적 가중치 우선 적용, 없으면 설정 파일 로드
            w = spectrum.dynamic_weights.get(lens_type)
            if w is None:
                w = config.get(f"lenses.{lens_type.value}", 1.0)
                
            weighted_sum += result.score * w
            weight_total += w
            
            insights.append(f"- {lens_type.value}: {result.insight}")

        final_score = weighted_sum / weight_total if weight_total > 0 else 0.0
        logger.info(f"Synthesize: 최종 점수 계산 완료 ({final_score:.2f}) [신뢰도: {spectrum.overall_confidence:.2f}]")
        
        if final_score > 0.4:
            summary = f"{spectrum.symbol}은(는) 6대 차원 전반에서 강력한 긍정 신호를 보내고 있습니다."
            recommendation = "매우 긍정적: 전략적 확장이 유효한 시점입니다."
        elif final_score > 0.1:
            summary = f"{spectrum.symbol}은(는) 전반적으로 양호하나 일부 차원에서 신중함이 필요합니다."
            recommendation = "신중한 낙관: 강점을 가진 차원 위주로 접근하십시오."
        else:
            summary = f"{spectrum.symbol}의 분석 결과, 신호가 혼조세이거나 리스크가 감지됩니다."
            recommendation = "관망 또는 경계: 추가적인 데이터 확인이 필요합니다."

        return PrismReport(
            symbol=spectrum.symbol,
            summary=summary,
            detailed_thoughts=spectrum,
            recommendation=recommendation
        )
