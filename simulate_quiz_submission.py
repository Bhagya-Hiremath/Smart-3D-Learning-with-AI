from app import app, QUESTIONS

def simulate_quiz_submission():
    """Simulate a quiz submission to test data processing"""
    print("=== Simulating Quiz Submission ===")
    
    # Get CS questions
    cs_questions = QUESTIONS.get("cs", [])
    print(f"Processing CS quiz with {len(cs_questions)} questions")
    
    # Simulate what would happen with correct answers
    print("\n--- Simulating correct answers ---")
    score = 0
    user_answers = []
    
    for i, q in enumerate(cs_questions, 1):
        correct_answer = q["answer"]
        user_answers.append(correct_answer)
        print(f"Question {i}: '{q['question']}'")
        print(f"  Correct answer: '{correct_answer}'")
        print(f"  Form field expected: q{i}")
        
        # Check if answer would be marked correct
        if correct_answer.strip() == correct_answer.strip():
            score += 1
            print(f"  ✓ Would be marked CORRECT (score: {score})")
        else:
            print(f"  ✗ Would be marked WRONG")
        print()
    
    print(f"Final score would be: {score}/{len(cs_questions)}")
    
    # Simulate what happens with wrong answers
    print("\n--- Simulating wrong answers ---")
    score = 0
    user_answers = []
    
    wrong_answers = [
        "Queue",  # Wrong for Q1 (should be "Stack")
        "Computer Personal Unit",  # Wrong for Q2 (should be "Central Processing Unit")
        "Bubble Sort",  # Wrong for Q3 (should be "Quick Sort")
        "Heap",  # Wrong for Q4 (should be "Stack")
        "Object-Oriented"  # Wrong for Q5 (should be "Sequential")
    ]
    
    for i, q in enumerate(cs_questions, 1):
        wrong_answer = wrong_answers[i-1] if i-1 < len(wrong_answers) else "No answer"
        user_answers.append(wrong_answer)
        print(f"Question {i}: '{q['question']}'")
        print(f"  User answer: '{wrong_answer}'")
        print(f"  Correct answer: '{q['answer']}'")
        print(f"  Form field expected: q{i}")
        
        # Check if answer would be marked correct
        if wrong_answer.strip() == q["answer"].strip():
            score += 1
            print(f"  ✓ Would be marked CORRECT (score: {score})")
        else:
            print(f"  ✗ Would be marked WRONG")
        print()
    
    print(f"Final score would be: {score}/{len(cs_questions)}")

if __name__ == "__main__":
    simulate_quiz_submission()