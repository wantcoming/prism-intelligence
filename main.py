import asyncio
import sys
import io

# 윈도우 한글 인코딩 문제 해결을 위한 설정
if sys.platform == 'win32':
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8')
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import argparse
import time
from core import ThinkingEngine
from core.lenses import (
    AnalysisLens, LogicLens, PhilosophyLens,
    MathLens, LanguageLens, EvolutionLens
)
from data import PrismInlet
from core.report_exporter import ReportExporter
from core.logger import logger

async def main():
    parser = argparse.ArgumentParser(description='Prism: The Neural Thinking Engine v2.0')
    parser.add_argument('symbol', nargs='?', help='분석할 종목 또는 대상 심볼')
    parser.add_argument('--save', action='store_true', help='리포트를 파일로 저장합니다')
    parser.add_argument('--format', choices=['json', 'md'], default='md', help='저장할 리포트의 형식')
    
    args = parser.parse_args()

    print("\n" + "="*50)
    print("   PRISM: THE NEURAL THINKING ENGINE v2.0")
    print("="*50)
    
    symbol = args.symbol
    if not symbol:
        try:
            raw_input = input("분석할 종목이나 대상을 입력하세요 (예: 삼성전자): ")
            symbol = raw_input.strip().replace('\ufeff', '') or "Sample_Asset"
        except EOFError:
            symbol = "삼성전자"

    total_start = time.time()
    
    # 1. 데이터 수집
    inlet = PrismInlet()
    raw_data = await inlet.fetch_data(symbol)
    
    # 2. 엔진 엔진 가동
    engine = ThinkingEngine()
    engine.register_lens(AnalysisLens(engine.brain))
    engine.register_lens(LogicLens(engine.brain))
    engine.register_lens(PhilosophyLens(engine.brain))
    engine.register_lens(MathLens(engine.brain))
    engine.register_lens(LanguageLens(engine.brain))
    engine.register_lens(EvolutionLens(engine.brain))
    
    # 3. 분석 수행 (성능 측정)
    analysis_start = time.time()
    spectrum = await engine.refract(raw_data)
    analysis_time = time.time() - analysis_start
    
    # 4. 합성
    report = engine.synthesize(spectrum)
    total_time = time.time() - total_start
    
    print("\n" + "🚀 [최종 분석 리포트 요약]")
    print(f"  ● 분석 대상: {report.symbol}")
    print(f"  ● 종합 요약: {report.summary}")
    print(f"  ● 전략 권고: {report.recommendation}")
    print(f"  ● 사고 신뢰도: {spectrum.overall_confidence * 100:.1f}%")
    print(f"  ● 총 소요 시간: {total_time:.2f}초 (분석: {analysis_time:.2f}초)")
    
    print("\n" + "⚖️ [AI 동적 가중치 분석 비중]")
    weight_str = " | ".join([f"{lt.value}: {w:.1f}" for lt, w in spectrum.dynamic_weights.items()])
    print(f"  {weight_str}")
    
    print("\n" + "🔍 [6대 차원별 AI 심층 인사이트]")
    print("-" * 50)
    for lens_type, res in spectrum.dimensions.items():
        score_bar = "█" * int(abs(res.score) * 10) + "░" * (10 - int(abs(res.score) * 10))
        sign = "+" if res.score >= 0 else "-"
        print(f"  [{lens_type.value.upper()}] ({sign}{abs(res.score):.2f}) [{score_bar}]")
        print(f"  → {res.insight}")
        if res.foundations:
            print(f"    근거: {', '.join(res.foundations)}")
        print()

    # 리포트 저장
    if args.save:
        if args.format == 'json':
            path = ReportExporter.save_json(report)
        else:
            path = ReportExporter.save_markdown(report)
        print(f"  [√] 리포트 파생 완료: {path}")

    print("="*50)
    print("  * Prism은 6대 차원 사고 모델링을 통해 최적의 결론을 도출합니다.")
    print("="*50 + "\n")

if __name__ == "__main__":
    async def run():
        try:
            await main()
        except KeyboardInterrupt:
            print("\n[!] 분석을 중단합니다.")
            sys.exit(0)
            
    asyncio.run(run())
