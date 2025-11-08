import requests
import random
import html

EDUCATION_CATEGORY = 9  # GK category
API_URL =f"https://opentdb.com/api.php?amount=10&category={EDUCATION_CATEGORY}&type=multiple"

def get_questions():
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data['response_code'] == 0 and data['results']:
            return data['results']
        return None
    
def quiz():
    questions = get_questions()
    if not questions:
        print("Failed to fetch questions. Please try again later.")
        return
    
    score = 0
    print("Welcome to GK quiz")
    for i,q in enumerate(questions, 1):
        # Decode HTML entities and prepare options
        question = html.unescape(q['question'])
        correct = html.unescape(q['correct_answer'])
        incorrect = [html.unescape(a) for a in q['incorrect_answers']]

        # Shuffle options
        options = incorrect + [correct]
        random.shuffle(options)

        # Display question and options
        print(f"Q{i}: {question}")
        for idx, option in enumerate(options, 1):
            print(f"{idx}. {option}")

        # Get and check user answer
        while True:
            try:
                answer = int(input("Your answer (1-4): "))
                if 1 <= answer <= 4:
                    break
                else:
                    print("Please enter a number between 1 and 4.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 4.")

        if options[answer - 1] == correct:
            print("✅Correct!")
            score += 1
        else:
            print(f"❌Wrong! Correct answer: {correct}")
    print(f"Final Score: {score}/{len(questions)}")
    print(f"Percentage: {(score/len(questions))*100:.1f}%")    

if __name__ == "__main__":
    quiz()  

