def chatbot():
    print("Chatbot: Hello! Type 'exit' to end the chat.")

    while True:
        user_input = input("You: ").lower().strip()

        if "hi" in user_input or "hello" in user_input:
            print("Chatbot: Hello! How can I assist you today?")

        elif "how are you" in user_input:
            print("Chatbot: I am functioning perfectly. Thanks for asking!")

        elif "your name" in user_input:
            print("Chatbot: I am a Rule-Based Chatbot created using Python.")

        elif "who created you" in user_input:
            print("Chatbot: I was created using Python programming.")

        elif "what can you do" in user_input:
            print("Chatbot: I can answer predefined questions related to Python, AI, data science, and internship information.")

        elif "internship" in user_input:
            print("Chatbot: This internship focuses on data analysis, chatbot development, and financial insights.")

        elif "skills required" in user_input:
            print("Chatbot: Basic Python knowledge, logical thinking, and data handling skills are required.")

        elif "skills will i learn" in user_input or "skills i will learn" in user_input:
            print("Chatbot: You will learn data extraction, financial analysis, Python programming, Excel, NLP, and data science tools.")

        elif "python" in user_input:
            print("Chatbot: Python is a high-level programming language widely used in AI, machine learning, web development, and data science.")

        elif "data science" in user_input:
            print("Chatbot: Data science is the process of analyzing data to extract useful insights using statistics and programming.")

        elif "machine learning" in user_input:
            print("Chatbot: Machine learning is a branch of AI that allows computers to learn patterns from data.")

        elif "artificial intelligence" in user_input or "ai" in user_input:
            print("Chatbot: Artificial Intelligence is the simulation of human intelligence by machines.")

        elif "chatbot" in user_input:
            print("Chatbot: A chatbot is a software program designed to simulate conversation with human users.")

        elif "nlp" in user_input:
            print("Chatbot: NLP stands for Natural Language Processing, which helps computers understand human language.")

        elif "why learn python" in user_input:
            print("Chatbot: Python is easy to learn and widely used in AI, automation, and data science.")

        elif "thank you" in user_input or "thanks" in user_input:
            print("Chatbot: You're welcome! Happy to help.")

        elif "help" in user_input:
            print("Chatbot: You can ask me about Python, AI, machine learning, data science, internship details, or chatbot technology.")

        elif "exit" in user_input:
            print("Chatbot: Goodbye! Have a great day!")
            break

        else:
            print("Chatbot: Sorry, I didn't understand that. Please try another question.")

chatbot()