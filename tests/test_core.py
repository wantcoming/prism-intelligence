import pytest
import asyncio
from core.thinking_engine import ThinkingEngine
from core.config_manager import config
from core.neural_brain import NeuralBrain
from data.inlet import PrismInlet
from schema.models import RawMarketData, LensType, ThoughtSpectrum, DimensionResult

# ============================================================
# 1. 엔진 기본 테스트
# ============================================================

@pytest.mark.asyncio
async def test_thinking_engine_initialization():
    engine = ThinkingEngine()
    assert engine.brain is not None
    assert len(engine.lenses) == 0

@pytest.mark.asyncio
async def test_config_manager_loading():
    weight = config.get("lenses.analysis")
    assert isinstance(weight, (int, float))
    assert weight == 1.2

@pytest.mark.asyncio
async def test_config_manager_default_fallback():
    val = config.get("nonexistent.key", "default_val")
    assert val == "default_val"

@pytest.mark.asyncio
async def test_engine_synthesis_logic():
    engine = ThinkingEngine()
    dimensions = {
        LensType.ANALYSIS: DimensionResult(lens=LensType.ANALYSIS, score=0.8, insight="Positive", foundations=[]),
        LensType.LOGIC: DimensionResult(lens=LensType.LOGIC, score=0.8, insight="Logical", foundations=[])
    }
    spectrum = ThoughtSpectrum(symbol="TEST", dimensions=dimensions)
    report = engine.synthesize(spectrum)
    
    assert report.symbol == "TEST"
    assert "긍정" in report.summary or "양호" in report.summary

# ============================================================
# 2. NeuralBrain 테스트
# ============================================================

@pytest.mark.asyncio
async def test_neural_brain_simulation_mode():
    brain = NeuralBrain()
    assert brain.is_connected == False

@pytest.mark.asyncio
async def test_neural_brain_ask_safe_parsing():
    """per: 없는 프롬프트에서도 IndexError 없이 작동"""
    brain = NeuralBrain()
    result = await brain.ask("데이터 분석가입니다", "잘못된 형식의 프롬프트")
    assert isinstance(result, str)
    assert len(result) > 0

@pytest.mark.asyncio
async def test_neural_brain_ask_with_per():
    """per: 포함된 프롬프트 정상 처리"""
    brain = NeuralBrain()
    result = await brain.ask("데이터 분석가입니다", "대상: TEST, PER: 12.5, ROE: 18.0")
    assert isinstance(result, str)

@pytest.mark.asyncio
async def test_neural_brain_dynamic_weights():
    brain = NeuralBrain()
    data = RawMarketData(
        symbol="TEST", price=50000.0,
        news_headlines=["혁신 기술 발표", "성장 전망 긍정"],
        financials={"PER": 12.0, "ROE": 15.0, "MarketCap": 100e12},
        timestamp="2026-01-01"
    )
    weights = await brain.calculate_weights(data)
    assert weights["evolution"] > 1.0  # "혁신" 키워드로 가중치 상승
    assert weights["analysis"] > 1.0   # 데이터 3개 이상 → 상승

# ============================================================
# 3. Inlet 데이터 수집 테스트
# ============================================================

@pytest.mark.asyncio
async def test_inlet_different_symbols():
    """다른 심볼 입력 시 다른 데이터 생성"""
    inlet = PrismInlet()
    data_a = await inlet.fetch_data("삼성전자")
    data_b = await inlet.fetch_data("Tesla")
    
    assert data_a.symbol != data_b.symbol
    assert data_a.financials["PER"] != data_b.financials["PER"]
    assert data_a.price != data_b.price

@pytest.mark.asyncio
async def test_inlet_realistic_market_cap():
    """MarketCap이 현실적인 범위인지 확인"""
    inlet = PrismInlet()
    data = await inlet.fetch_data("TEST")
    mcap = data.financials["MarketCap"]
    assert 50e12 <= mcap <= 550e12  # 50조 ~ 550조 범위

# ============================================================
# 4. 렌즈별 점수 테스트
# ============================================================

@pytest.mark.asyncio
async def test_analysis_lens_score_varies():
    from core.lenses.analysis_lens import AnalysisLens
    lens = AnalysisLens()
    
    # 좋은 데이터 (낮은 PER, 높은 ROE)
    good_data = RawMarketData(
        symbol="GOOD", price=50000, news_headlines=["테스트"],
        financials={"PER": 8.0, "ROE": 20.0}, timestamp="2026-01-01"
    )
    # 나쁜 데이터 (높은 PER, 낮은 ROE)
    bad_data = RawMarketData(
        symbol="BAD", price=50000, news_headlines=["테스트"],
        financials={"PER": 40.0, "ROE": 5.0}, timestamp="2026-01-01"
    )
    
    good_result = await lens.think(good_data)
    bad_result = await lens.think(bad_data)
    
    assert good_result.score > bad_result.score

@pytest.mark.asyncio
async def test_language_lens_sentiment():
    from core.lenses.language_lens import LanguageLens
    lens = LanguageLens()
    
    pos_data = RawMarketData(
        symbol="POS", price=50000,
        news_headlines=["시장 낙관적 전망", "실적 폭증 기대"],
        financials={"PER": 15.0}, timestamp="2026-01-01"
    )
    neg_data = RawMarketData(
        symbol="NEG", price=50000,
        news_headlines=["경기 둔화 우려", "하락 위기 심화"],
        financials={"PER": 15.0}, timestamp="2026-01-01"
    )
    
    pos_result = await lens.think(pos_data)
    neg_result = await lens.think(neg_data)
    
    assert pos_result.score > neg_result.score

@pytest.mark.asyncio
async def test_math_lens_peg_ratio():
    from core.lenses.math_lens import MathLens
    lens = MathLens()
    
    # PEG < 1 (저평가 성장성)
    low_peg = RawMarketData(
        symbol="LOW", price=50000, news_headlines=["테스트"],
        financials={"PER": 10.0, "ROE": 20.0}, timestamp="2026-01-01"
    )  # PEG = 0.5
    
    # PEG > 2 (고평가)
    high_peg = RawMarketData(
        symbol="HIGH", price=50000, news_headlines=["테스트"],
        financials={"PER": 40.0, "ROE": 5.0}, timestamp="2026-01-01"
    )  # PEG = 8.0
    
    low_result = await lens.think(low_peg)
    high_result = await lens.think(high_peg)
    
    assert low_result.score > high_result.score

@pytest.mark.asyncio
async def test_logic_lens_cross_validation():
    from core.lenses.logic_lens import LogicLens
    lens = LogicLens()
    
    # 데이터 완전 + 정합성 양호
    good_data = RawMarketData(
        symbol="OK", price=50000,
        news_headlines=["안정적 실적"],
        financials={"PER": 15.0, "ROE": 12.0}, timestamp="2026-01-01"
    )
    # 데이터 없음
    empty_data = RawMarketData(
        symbol="EMPTY", price=50000,
        news_headlines=[], financials={}, timestamp="2026-01-01"
    )
    
    good_result = await lens.think(good_data)
    empty_result = await lens.think(empty_data)
    
    assert good_result.score > empty_result.score

@pytest.mark.asyncio
async def test_score_within_bounds():
    """모든 렌즈 점수가 -1 ~ 1 범위 안에 있는지 확인"""
    from core.lenses.analysis_lens import AnalysisLens
    from core.lenses.logic_lens import LogicLens
    from core.lenses.philosophy_lens import PhilosophyLens
    from core.lenses.math_lens import MathLens
    from core.lenses.language_lens import LanguageLens
    from core.lenses.evolution_lens import EvolutionLens
    
    data = RawMarketData(
        symbol="BOUND", price=99999, news_headlines=["테스트 뉴스"],
        financials={"PER": 20.0, "ROE": 10.0, "MarketCap": 200e12},
        timestamp="2026-01-01"
    )
    
    lenses = [AnalysisLens(), LogicLens(), PhilosophyLens(), MathLens(), LanguageLens(), EvolutionLens()]
    for lens in lenses:
        result = await lens.think(data)
        assert -1.0 <= result.score <= 1.0, f"{result.lens} 점수 범위 초과: {result.score}"
