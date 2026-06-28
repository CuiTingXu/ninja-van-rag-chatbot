from chatbot.agent import CustomerSupportAgent
import os

def run_tests():
    # Set paths relative to the script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    faq_path = os.path.join(base_dir, 'data', 'faqs.json')
    tracking_path = os.path.join(base_dir, 'data', 'tracking.json')
    ct_path = os.path.join(base_dir, 'data', 'control_tower_results.json')

    # Initialize Agent
    agent = CustomerSupportAgent(faq_path, tracking_path, ct_path)

    test_cases = [
        ("How do I track my Olist order?", "tracking ID"),
        ("SHP123456", "Status: In Transit"),
        ("I want to file a complaint", "Connecting you now"),
        ("My delivery is delayed", "[Demand Agent]"),
        ("What are the delivery hours in Sao Paulo?", "9 AM")
    ]

    print("--- Starting Chatbot Verification Tests ---")
    all_passed = True
    for query, expected in test_cases:
        response = agent.handle_query(query)
        print(f"Query: {query}")
        print(f"Response: {response}")
        if expected in response:
            print("✅ Result: Passed")
        else:
            print(f"❌ Result: Failed (Expected keyword '{expected}' not found)")
            all_passed = False
        print("-" * 30)

    if all_passed:
        print("🎉 ALL TESTS PASSED!")
    else:
        print("⚠️ SOME TESTS FAILED.")

if __name__ == "__main__":
    run_tests()
