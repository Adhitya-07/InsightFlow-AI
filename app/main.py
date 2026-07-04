from app.agents.business_agent import BusinessAgent


def main():
    print("=" * 50)
    print("🚀 Welcome to InsightFlow AI")
    print("=" * 50)

    agent = BusinessAgent()

    question = input("\nAsk your business question: ")

    answer = agent.ask(question)

    print("\nGemini Response:\n")
    print(answer)


if __name__ == "__main__":
    main()