# 분석 임계값 및 키워드 사전 정의

class AnalysisThresholds:
    PER_GOOD = 15.0
    PER_BAD = 30.0
    ROE_GOOD = 12.0
    ROE_SCORE_GOOD = 0.4
    ROE_SCORE_MID = 0.2
    ROE_SCORE_BAD = -0.1

class PhilosophyKeywords:
    POSITIVE = [
        "혁신", "최초", "비전", "가치", "미래", "선도", "개척",
        "돌파", "변혁", "창조", "지속가능", "ESG", "사회공헌",
        "기술력", "특허", "R&D", "투자", "확장", "글로벌", "인류"
    ]

class LanguageKeywords:
    POSITIVE = [
        "낙관", "폭증", "기대", "최초", "성공", "호조", "급등",
        "강세", "돌파", "신고가", "회복", "개선", "확대", "증가", "상승"
    ]
    NEGATIVE = [
        "우려", "둔화", "쇼크", "하락", "위기", "악화", "감소",
        "부진", "적자", "손실", "리스크", "불안", "침체", "급락", "쇼크"
    ]

class EvolutionConstants:
    MCAP_PREDATOR = 100e12
    GROWTH_KEYWORDS = ["성장", "미래", "진화", "적응", "점형", "포식"]
