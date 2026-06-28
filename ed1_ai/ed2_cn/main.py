import sys
import os
from chatbot.agent import CustomerSupportAgent

def main():
    # Set paths relative to the script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    faq_path = os.path.join(base_dir, 'data', 'faqs.json')
    tracking_path = os.path.join(base_dir, 'data', 'tracking.json')
    ct_path = os.path.join(base_dir, 'data', 'control_tower_results.json')

    # Initialize Agent
    agent = CustomerSupportAgent(faq_path, tracking_path, ct_path)

    print("="*50)
    print("      Ninja Van AI Customer Support (RAG Chatbot)      ")
    print("="*50)
    print("Welcome to the Ninja Van AI customer support assistant!")
    print("Ask about delivery policies, tracking, or enter a tracking ID (e.g., SHP123456).")
    print("(Type 'exit' to quit)")
    print("-" * 50)

    while True:
        try:
            user_input = input("User: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
            
            if not user_input.strip():
                continue

            response = agent.handle_query(user_input)
            print(f"NinjaBot: {response}")
            print("-" * 30)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
