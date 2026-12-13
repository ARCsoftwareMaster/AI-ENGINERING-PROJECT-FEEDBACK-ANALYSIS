from dotenv import load_dotenv
from groq import Groq

load_dotenv()

groq = Groq()

def classify_with_llm(log_msg):
    prompt = f'''logmessage: {log_msg}'''
    
    chat_completions = groq.chat.completions.create(
        model="",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
            ]
        )
    
    print(chat_completions.choices[0].message.content)
    
if __name__ == "__main__":
    print(classify_with_llm(
        ""
    ))
    
    print(classify_with_llm(
        ""
    ))