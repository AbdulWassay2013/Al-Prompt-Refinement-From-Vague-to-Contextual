from Groq import generate_response

def prompt_engineering_activity():
    print("Welcome to The AI Prompt Engineering tutorial")
    vague = input("Enter A vague Prompt: ")
    print("\nAI's Response To Vague Prompt")
    print(generate_response(vague))

    specific = input("\nNow Make it More Specific: ")
    print("\nAI's Response To Specific Prompt")
    print(generate_response(specific))

    context = input("\nNow, Add context to your Specific Prompt: ")
    print("\nAI's Response To Specific Prompt")
    print(generate_response(context))

    print("Reflection ")
    print("1.How did AI response Change")
    print("2.How did AI response Improve")
    print("3.Which Prompt Is Most relevant")
prompt_engineering_activity()