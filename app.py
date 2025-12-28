from kiro import Kiro

def main():
    # Initialize Kiro
    kiro = Kiro()

    print("Jharkhand Local Guide (Powered by Kiro)")
    print("Ask me about Jharkhand food, culture, or festivals.")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Dhanyavaad! Phir milenge.")
            break

        response = kiro.ask(user_input)
        print("Guide:", response)
        print()

if __name__ == "__main__":
    main()
