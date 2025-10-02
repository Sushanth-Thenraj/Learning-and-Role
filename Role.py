import os
import google.generativeai as genai
import config

# Configure the Gemini API key
genai.configure(api_key=config.GEMINI_API_KEY)

# Initialize the model
model = genai.GenerativeModel(model_name="gemini-2.0-flash")

def generate_response(prompt, temperature=0.7):
    try:
        response = model.generate_content(
            prompt,
            generation_config={
                "temperature": temperature
            }
        )
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"

def reinforcement_learning_activity():
    print("--- Reinforcement Learning Activity ---")
    prompt = input("Enter a prompt for the AI (Example: Describe the Lion): ")
    initial_response = generate_response(prompt)
    print(f"\nInitial Response:\n{initial_response}")

    rating = input("\nRate the response on a scale of 1 to 5: ")
    feedback = input("Give any tips and details to add: ")

    improvement_prompt = (
        f"{initial_response}\n\nUser Rating: {rating}\nUser Feedback: {feedback}\n"
        "Please improve the above response based on the user's rating and feedback."
    )
    improved_response = generate_response(improvement_prompt)
    print(f"\nImproved Response:\n{improved_response}")

    print("\n--- Reflection Questions ---")
    print("1. How did the feedback influence the improved response?")
    print("2. What did you understand about learning from feedback from the point of AI?")

def role_based_activity():
    print("--- Role-Based Interaction Activity ---")
    category = input("Pick a category (Ex: Science, History, Literature): ")
    item = input(f"Pick an item from the category {category} (Ex: If Science, then Black Hole): ")

    teacher_prompt = (
        f"You are a knowledgeable {category} teacher. "
        f"Explain the concept of {item} in simple terms suitable for a beginner."
    )
    expert_prompt = (
        f"You are an expert in {category}. "
        f"Provide a detailed and technical explanation of {item}, including recent advancements and research."
    )

    teacher_response = generate_response(teacher_prompt)
    expert_response = generate_response(expert_prompt)

    print(f"\nTeacher Response:\n{teacher_response}")
    print(f"\nExpert Response:\n{expert_response}")

    print("\n--- Reflection Questions ---")
    print("1. How did the responses differ based on the assigned roles?")
    print("2. How can role-based prompts be used to tailor AI responses for different audiences?")

def run_activity():
    print("Choose an activity:")
    print("1. Reinforcement Learning")
    print("2. Role-Based Interaction")
    choice = input("Enter 1 or 2: ")

    if choice == "1":
        reinforcement_learning_activity()
    elif choice == "2":
        role_based_activity()
    else:
        print("Invalid choice. Please enter 1 or 2.")

if __name__ == "__main__":
    run_activity()