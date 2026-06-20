import datetime


def display_help():
    print("\nAvailable Commands:")
    print("- hello / hi")
    print("- how are you")
    print("- what is your name")
    print("- who created you")
    print("- what is ai")
    print("- what is machine learning")
    print("- what is python")
    print("- what is programming")
    print("- what is data science")
    print("- what is data analytics")
    print("- what is full stack development")
    print("- what is cloud computing")
    print("- what is cybersecurity")
    print("- what is an internship")
    print("- why should i learn python")
    print("- motivate me")
    print("- tell me a joke")
    print("- date")
    print("- time")
    print("- help")
    print("- bye / exit / quit\n")


def chatbot():
    responses = {
        # Greetings
        "hello": "Hello! How can I assist you today?",
        "hi": "Hi! Nice to meet you.",
        "good morning": "Good Morning! Wishing you a productive day ahead.",
        "good afternoon": "Good Afternoon! Hope your day is going well.",
        "good evening": "Good Evening! Hope you had a great day.",
        "good night": "Good Night! Have a restful sleep.",
        "nice to meet you": "Nice to meet you too!",

        # Personal Information
        "how are you": "I'm doing great. Thank you for asking!",
        "what is your name": "I am a Rule-Based AI Chatbot.",
        "who created you": "I was created using Python as an internship project.",
        "where are you from": "I exist inside this Python application.",
        "are you human": "No, I am a chatbot created using Python.",
        "do you like coding": "Absolutely! Coding is what I was built for.",

        # AI & Technology
        "what is ai": "Artificial Intelligence enables machines to simulate human intelligence.",
        "what is machine learning": "Machine Learning is a branch of AI that learns from data.",
        "what is python": "Python is a beginner-friendly programming language used in AI, Data Science, and Web Development.",
        "what is programming": "Programming is the process of writing instructions that a computer can execute.",
        "what is software": "Software is a collection of programs that tell a computer what to do.",
        "what is hardware": "Hardware refers to the physical components of a computer.",
        "what is cloud computing": "Cloud computing provides computing services over the internet.",
        "what is cybersecurity": "Cybersecurity protects systems and data from digital attacks.",
        "what is data science": "Data Science extracts useful insights from data using statistics and programming.",
        "what is data analytics": "Data Analytics focuses on analyzing data to support decision-making.",
        "what is full stack development": "Full Stack Development involves both frontend and backend web development.",

        # Education & Career
        "what is an internship": "An internship provides practical work experience in a professional environment.",
        "why should i learn python": "Python is easy to learn, versatile, and highly demanded in the industry.",
        "how can i improve my coding skills": "Practice daily, build projects, and solve coding challenges.",
        "how can i get a job": "Build strong skills, create projects, prepare a resume, and apply consistently.",
        "what is a project": "A project is a practical implementation of knowledge to solve a problem.",
        "why are projects important": "Projects help showcase your skills and improve practical experience.",

        # Motivation
        "motivate me": "Success doesn't come from what you do occasionally. It comes from what you do consistently.",
        "give me a quote": "Dream big, work hard, stay focused, and never stop learning.",
        "i am tired": "Take a short break, refresh yourself, and come back stronger.",
        "i failed": "Failure is not the opposite of success; it is part of success.",
        "how can i stay motivated": "Set goals, track progress, and celebrate small achievements.",

        # Fun
        "tell me a joke": "Why do programmers prefer dark mode? Because light attracts bugs!",
        "can you sing": "Sorry, I can't sing, but I can chat with you.",
        "can you dance": "I can't dance, but I can help you learn new things.",
        "what is your favorite language": "My favorite language is Python because it is simple and powerful.",

        # Gratitude
        "thank you": "You're welcome! Happy to help.",
        "thanks": "My pleasure! Let me know if you need anything else.",

        # Features
        "what can you do": "I can answer predefined questions, provide motivation, tell jokes, and display date and time."
    }

    print("=" * 60)
    print("             RULE-BASED AI CHATBOT")
    print("=" * 60)
    print("Type 'help' to view available commands.")
    print("Type 'bye', 'exit', or 'quit' to close the chatbot.")
    print("=" * 60)

    while True:
        user_input = input("\nYou: ").strip().lower()

        if user_input in ["bye", "exit", "quit"]:
            print("Bot: Goodbye! Have a wonderful day.")
            break

        elif user_input == "time":
            current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
            print(f"Bot: Current Time: {current_time}")

        elif user_input == "date":
            current_date = datetime.datetime.now().strftime("%d-%m-%Y")
            print(f"Bot: Today's Date: {current_date}")

        elif user_input == "help":
            display_help()

        elif user_input in responses:
            print("Bot:", responses[user_input])

        else:
            print("Bot: Sorry, I don't understand that question. Type 'help' to see available commands.")


if __name__ == "__main__":
    chatbot()
