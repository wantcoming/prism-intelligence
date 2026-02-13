from schema.models import RawMarketData
from datetime import datetime

class PrismInlet:
    """Prism의 감각 기관: 외부 데이터를 수집하여 RawMarketData로 규격화"""
    
    async def fetch_data(self, symbol: str) -> RawMarketData:
        # Phase 7: 실제 API 연동을 위한 전처리기 및 시뮬레이션 고도화
        print(f"[*] '{symbol}'에 대한 데이터를 외부 소스로부터 수집 중...")
        
        # 간단한 해시/랜덤성 부여 (심벌별로 다른 결과 유도)
        seed = sum(ord(c) for c in symbol)
        price = 50000.0 + (seed % 100000)
        per = 10.0 + (seed % 30)
        roe = 5.0 + (seed % 25)
        
        headlines = [
            f"{symbol}: 차세대 기술 혁신 발표로 시장 주목",
            f"글로벌 공급망 재편과 {symbol}의 전략적 위치",
            f"{symbol} 실적 전망 분석 - 전문가 '낙관적'"
        ]
        
        return RawMarketData(
            symbol=symbol,
            price=float(price),
            news_headlines=headlines,
            financials={"PER": float(per), "ROE": float(roe), "MarketCap": float(50e12 + (seed % 500) * 1e12)},
            timestamp=datetime.now().isoformat()
        )
