def rule_based_chatbot():
    # KNOWLEDGE BASE: Dictionary containing distinct user intents
    responses = {
        "hello": "Hi there! Welcome to DecodeLabs. How can I help you today?",
        "hi": "Hello! Ready to build some intelligent systems?",
        "help": "I can assist you with basic queries. Ask me about our training program!",
        "what is your purpose": "I am a deterministic logic engine built to provide reliable guardrails.",
        "status": "All systems operational. Operational efficiency is at O(1) constant time.",
        "bye": "Goodbye! Keep coding."
    }
    
    print("--- DecodeLabs Rule-Based Chatbot Activated ---")
    print("Type 'exit' or 'bye' to quit.\n")
    
    # 1. INPUT LOOP: Continuous 'while' cycle
    while True:
        # Capture raw input
        raw_input = input("You: ")
        
        # 2. SANITIZATION: Handle casing and trailing whitespace
        clean_input = raw_input.lower().strip()
        
        # 5. EXIT STRATEGY: Clean break command
        if clean_input in ['exit', 'bye']:
            if clean_input in responses:
                print(f"Bot: {responses[clean_input]}")
            else:
                print("Bot: Goodbye!")
            break
            
        # 4. FALLBACK: Atomic operation handle for lookup + fallback
        reply = responses.get(clean_input, "I do not understand. Please try another phrase.")
        print(f"Bot: {reply}\n")

if __name__ == "__main__":
    rule_based_chatbot()