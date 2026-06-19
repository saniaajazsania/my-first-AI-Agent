"""
main.py
The entry point for the conversational agent application.
Runs a console-based chat loop that handles user inputs and queries the Agent.
"""

import sys
# Import config first to trigger API Key validation before anything else
import config
from agent import Agent

def main():
    print("=" * 60)
    print("         Gemini Conversational AI Agent (CLI)")
    print("=" * 60)
    print("Starting up... loading configuration and history...")
    
    # Initialize the Agent
    # This will load history.json automatically if it exists.
    try:
        agent = Agent()
        print("Agent is ready! Type your message to start chatting.")
        print("To exit the chat, type 'exit' or 'quit'.")
        print("-" * 60)
    except Exception as e:
        print(f"\n[Error] Failed to initialize the Agent: {e}")
        sys.exit(1)

    while True:
        try:
            # Prompt the user for input
            user_input = input("You: ").strip()
            
            # Skip empty inputs
            if not user_input:
                continue
            
            # Check for exit commands
            if user_input.lower() in ["exit", "quit"]:
                print("\nAgent: Goodbye! Have a great day!")
                print("=" * 60)
                break
            
            # Display a temporary thinking indicator
            print("Agent: Thinking...", end="\r", flush=True)
            
            # Call the agent to get a response
            response_text = agent.send_message(user_input)
            
            # Clear the thinking indicator line
            print(" " * 25, end="\r")
            
            # Print the agent's response
            print(f"Agent: {response_text}")
            print("-" * 60)
            
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\nAgent: Goodbye! Have a great day!")
            print("=" * 60)
            break
        except Exception as e:
            print(f"\n[Error] Something went wrong: {e}")
            print("-" * 60)

if __name__ == "__main__":
    main()
