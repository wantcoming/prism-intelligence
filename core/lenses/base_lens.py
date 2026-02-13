from abc import ABC, abstractmethod
from schema.models import RawMarketData, DimensionResult

class BaseLens(ABC):
    """Prism의 모든 사고 렌즈가 상속받아야 하는 추상 베이스 클래스"""
    
    @abstractmethod
    async def think(self, data: RawMarketData) -> DimensionResult:
        """데이터를 받아 해당 차원의 관점에서 사고 수행"""
        pass
