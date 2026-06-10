from app import QUESTIONS

def test_quiz_processing():
    """Test the quiz processing logic directly"""
    print("=== Direct Quiz Processing Test ===")
    
    # Get CS questions
    subject_q = QUESTIONS.get("cs", [])
    print(f"Found {len(subject_q)} questions for CS quiz")
    
    # Simulate form data with correct answers
    form_data = {
        "q1": "Stack",
        "q2": "Central Processing Unit",
        "q3": "Quick Sort",
        "q4": "Stack",
        "q5": "Sequential"
    }
    
    print(f"Simulated form data: {form_data}")
    
    # Process the quiz as the backend would
    score = 0
    user_answers = []
    
    print("\n--- Processing Questions ---")
    for i, q in enumerate(subject_q, 1):
        selected = form_data.get(f"q{i}")
        user_answers.append(selected or "No answer")
        
        print(f"Question {i}: '{q['question']}'")
        print(f"  Selected: '{selected}'")
        print(f"  Correct:  '{q['answer']}'")
        
        # Compare answers
        selected_stripped = selected.strip() if selected else ""
        correct_answer_stripped = q["answer"].strip()
        
        print(f"  Comparison: '{selected_stripped}' == '{correct_answer_stripped}' -> {selected_stripped == correct_answer_stripped}")
        
        if selected_stripped == correct_answer_stripped:
            score += 1
            print(f"  ✓ CORRECT (score: {score})")
        else:
            print(f"  ✗ WRONG")
        print()
    
    print(f"Final score: {score}/{len(subject_q)}")
    
    # Test with wrong answers
    print("\n--- Testing with Wrong Answers ---")
    wrong_form_data = {
        "q1": "Queue",  # Wrong
        "q2": "Central Processing Unit",  # Correct
        "q3": "Bubble Sort",  # Wrong
        "q4": "Heap",  # Wrong
        "q5": "Object-Oriented"  # Wrong
    }
    
    score = 0
    user_answers = []
    
    for i, q in enumerate(subject_q, 1):
        selected = wrong_form_data.get(f"q{i}")
        user_answers.append(selected or "No answer")
        
        selected_stripped = selected.strip() if selected else ""
        correct_answer_stripped = q["answer"].strip()
        
        if selected_stripped == correct_answer_stripped:
            score += 1
    
    print(f"Final score with wrong answers: {score}/{len(subject_q)}")

if __name__ == "__main__":
    test_quiz_processing()