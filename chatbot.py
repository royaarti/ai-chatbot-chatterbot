from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import os


bot = ChatBot(
    'InternBot',
    storage_adapter='chatterbot.storage.SQLStorageAdapter',
    database_uri='sqlite:///database.db'
)

trainer = ChatterBotCorpusTrainer(bot)

print("Please wait... AI is training on basic conversations...")
trainer.train("chatterbot.corpus.english.greetings")
trainer.train("chatterbot.corpus.english.conversations")

if __name__ == "__main__":
    print("\n====================================")
    print("      AI CHATBOT IS NOW LIVE!       ")
    print("====================================")
    print("Type 'exit' to stop the chat.\n")
    
    while True:
        try:
            user_input = input("You: ")
            
            # Exit condition
            if user_input.lower() == 'exit':
                print("Bot: Goodbye! Have a great day ahead! 👋")
                break
                
            if user_input.strip() == "":
                continue
                
            bot_response = bot.get_response(user_input)
            print(f"Bot: {bot_response}")
            
        except (KeyboardInterrupt, SystemExit):
            print("\nBot: Goodbye!")
            break