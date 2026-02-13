import pytest
import os
import shutil
from core import ThinkingEngine
from core.lenses import AnalysisLens, LogicLens, PhilosophyLens, MathLens, LanguageLens, EvolutionLens
from data import PrismInlet
from core.report_exporter import ReportExporter

@pytest.mark.asyncio
async def test_full_pipeline_end_to_end():
    """전체 분석 파이프라인 E2E 테스트"""
    symbol = "삼성전자"
    
    # 1. 데이터 수집
    inlet = PrismInlet()
    raw_data = await inlet.fetch_data(symbol)
    assert raw_data.symbol == symbol
    
    # 2. 엔진 초기화 및 렌즈 등록
    engine = ThinkingEngine()
    engine.register_lens(AnalysisLens(engine.brain))
    engine.register_lens(LogicLens(engine.brain))
    engine.register_lens(PhilosophyLens(engine.brain))
    engine.register_lens(MathLens(engine.brain))
    engine.register_lens(LanguageLens(engine.brain))
    engine.register_lens(EvolutionLens(engine.brain))
    
    # 3. 분석 및 합성
    spectrum = await engine.refract(raw_data)
    report = engine.synthesize(spectrum)
    
    # 4. 검증
    assert report.symbol == symbol
    assert len(spectrum.dimensions) == 6
    assert report.summary is not None
    # 핵심 키워드가 포함되어 있는지 확인
    categories = ["긍정적", "낙관", "관망", "경계"]
    assert any(cat in report.recommendation for cat in categories)

@pytest.mark.asyncio
async def test_report_export_feature():
    """리포트 저장 기능 테스트"""
    test_dir = "test_reports"
    if os.path.exists(test_dir):
        shutil.rmtree(test_dir)
        
    inlet = PrismInlet()
    data = await inlet.fetch_data("Apple")
    engine = ThinkingEngine()
    engine.register_lens(AnalysisLens(engine.brain))
    spectrum = await engine.refract(data)
    report = engine.synthesize(spectrum)
    
    # MD 저장 테스트
    md_path = ReportExporter.save_markdown(report, output_dir=test_dir)
    assert os.path.exists(md_path)
    assert md_path.endswith(".md")
    
    # JSON 저장 테스트
    json_path = ReportExporter.save_json(report, output_dir=test_dir)
    assert os.path.exists(json_path)
    assert json_path.endswith(".json")
    
    # 청소
    shutil.rmtree(test_dir)

@pytest.mark.asyncio
async def test_dynamic_weight_integrity():
    """동적 가중치가 합산 시 1.0 이상인지(유효성) 확인"""
    inlet = PrismInlet()
    data = await inlet.fetch_data("Tesla")
    engine = ThinkingEngine()
    spectrum = await engine.refract(data)
    
    assert len(spectrum.dynamic_weights) > 0
    total_w = sum(spectrum.dynamic_weights.values())
    assert total_w >= 6.0 # 6개 렌즈 기본 1.0씩
