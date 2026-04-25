import os
import sys
from model import ChatBotModel

def main():
    print("--- Job Bot Model Training ---")
    
    # Define paths
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    intents_path = os.path.join(backend_dir, 'data', 'intents.json')
    model_path = os.path.join(backend_dir, 'model.pkl')
    
    if not os.path.exists(intents_path):
        print(f"Error: Could not find intents file at {intents_path}")
        return

    print(f"Loading intents from: {intents_path}")
    bot = ChatBotModel(intents_path=intents_path, model_path=model_path)
    
    print("Preprocessing and Training... (This may take a few seconds)")
    try:
        bot.train()
        print("\nSUCCESS!")
        print(f"Model saved to: {model_path}")
        print("\nYou can now start your Flask server with: python app.py")
        
        # Test a prediction
        test_query = "Find me a python job"
        intent = bot.predict_intent(test_query)
        print(f"\nTest Prediction:")
        print(f"Query: '{test_query}' -> Predicted Intent: '{intent}'")
        
    except Exception as e:
        print(f"\nAn error occurred during training: {e}")

if __name__ == "__main__":
    main()
