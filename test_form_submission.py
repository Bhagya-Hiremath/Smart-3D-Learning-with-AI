import requests
from bs4 import BeautifulSoup

def test_form_submission():
    """Test actual form submission to see what data is sent"""
    print("=== Form Submission Test ===")
    
    # First, let's get the quiz page to see the actual HTML
    try:
        session = requests.Session()
        
        # Login first (we'll need to be logged in)
        print("Logging in...")
        login_data = {
            "email": "testuser@example.com",
            "password": "testpassword123"
        }
        login_response = session.post("http://127.0.0.1:5000/login", data=login_data)
        print(f"Login status: {login_response.status_code}")
        
        # Get the CS quiz page
        print("Getting CS quiz page...")
        quiz_response = session.get("http://127.0.0.1:5000/quiz/cs")
        print(f"Quiz page status: {quiz_response.status_code}")
        
        # Parse the HTML to see the form structure
        soup = BeautifulSoup(quiz_response.text, 'html.parser')
        form = soup.find('form', {'id': 'quizForm'})
        
        if form:
            print("Found quiz form")
            questions = soup.find_all('div', {'class': 'quiz-question'})
            print(f"Found {len(questions)} questions")
            
            # Print form details
            print("Form action:", form.get('action'))
            print("Form method:", form.get('method'))
            
            # Print each question
            for i, question_div in enumerate(questions, 1):
                question_text = question_div.find('h3')
                if question_text:
                    print(f"Question {i}: {question_text.text}")
                
                # Find radio buttons for this question
                radios = question_div.find_all('input', {'type': 'radio'})
                print(f"  Radio buttons: {len(radios)}")
                for radio in radios:
                    print(f"    Name: {radio.get('name')}, Value: {radio.get('value')}")
        else:
            print("Quiz form not found")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_form_submission()