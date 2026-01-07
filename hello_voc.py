def analyze_customer_feedback(feedback_text: str) -> dict:
    """
    고객 피드백 텍스트를 분석하여 감정과 점수를 반환합니다.
    
    Args:
        feedback_text: 고객 피드백 텍스트 (문자열)
    
    Returns:
        dict: {
            'sentiment': '긍정' or '중립' or '부정',
            'score': 0~1 사이의 점수 (float)
        }
    
    규칙:
        - '좋다', '만족', '추천' 포함 → 긍정
        - '싫다', '불만', '최악' 포함 → 부정
        - 그 외 → 중립
    """
    # 긍정 키워드
    positive_keywords = ['좋다', '만족', '추천']
    # 부정 키워드
    negative_keywords = ['싫다', '불만', '최악']
    
    # 긍정 키워드 체크
    for keyword in positive_keywords:
        if keyword in feedback_text:
            return {'sentiment': '긍정', 'score': 0.8}
    
    # 부정 키워드 체크
    for keyword in negative_keywords:
        if keyword in feedback_text:
            return {'sentiment': '부정', 'score': 0.2}
    
    # 그 외는 중립
    return {'sentiment': '중립', 'score': 0.5}


# 테스트 코드
if __name__ == "__main__":
    # 테스트 케이스 1: 긍정 예상
    test1 = "이 제품 정말 좋아요! 추천합니다."
    result1 = analyze_customer_feedback(test1)
    print("테스트 1:")
    print(result1)
    print()
    
    # 테스트 케이스 2: 부정 예상
    test2 = "최악의 배송 경험입니다."
    result2 = analyze_customer_feedback(test2)
    print("테스트 2:")
    print(result2)
    print()
    
    # 테스트 케이스 3: 중립 예상
    test3 = "그냥 그래요."
    result3 = analyze_customer_feedback(test3)
    print("테스트 3:")
    print(result3)
    print()

