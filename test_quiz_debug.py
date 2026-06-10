from app import app, QUESTIONS

def test_quiz_data():
    """Test the quiz data structure and indexing"""
    print("=== Quiz Data Structure Test ===")
    
    # Test CS quiz
    cs_questions = QUESTIONS.get("cs", [])
    print(f"CS Quiz - Total questions: {len(cs_questions)}")
    
    for i, q in enumerate(cs_questions, 1):
        print(f"\nQuestion {i}:")
        print(f"  Text: {q['question']}")
        print(f"  Options: {q['options']}")
        print(f"  Answer: {q['answer']}")
        print(f"  Form field name should be: q{i}")
        
    print("\n=== Expected Form Data ===")
    print("When submitting answers, the form should contain:")
    for i in range(1, len(cs_questions) + 1):
        print(f"  q{i} = [selected answer]")
        
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    test_quiz_data()