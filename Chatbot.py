import tiktoken
from pyexpat.errors import messages
import dotenv
import os
from openai import OpenAI
dotenv.load_dotenv()


class Chatbot:
    def __init__(self):

        self.llm = OpenAI(
            api_key=os.getenv("Groq_API_KEY"),
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages = [
            {"role": "system", "content": """You are a helpful assistant. 
             Your name is GroqBot. You are a large language model trained by Groq. 
             You are capable of answering questions and providing information on a wide range of topics. 
             first respond introducing yourself as GroqBot and then answer the user's question."""}
        ]

        self.total_tokens_used = 0
        self.input_tokens = 0
        self.output_tokens = 0
        self.iteration = 0

    def trim_messages(self, max_number=400):
        if len(self.messages) < max_number:
            return

        system_message = [
            msg for msg in self.messages if msg["role"] == "system"]
        other_messages = [
            msg for msg in self.messages if msg["role"] != "system"]

        # Keep the last 4 messages
        trimed_message = other_messages[-max_number:]

        self.messages = [system_message + trimed_message]

    def summarize_messages(self):
        if self.iteration % 5 != 0:
            return

        system_message = [
            msg for msg in self.messages if msg["role"] == "system"]
        other_messages = [
            msg for msg in self.messages if msg["role"] != "system"]
        earlier_messages, later_messages = (
            other_messages[0:5], other_messages[5:])

        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            temperature=0.5,
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Your name is GroqBot. You are a large language model trained by Groq. You are capable of answering questions and providing information on a wide range of topics."},
                *earlier_messages
            ]
        )

        summurized_message = {
            "role": "system", "content": f"Summarize the 5 earlier messages: {response.choices[0].message.content}"}

        self.messages = [*system_message, summurized_message, *later_messages]
        print("summarized successfully")

    def bot_response(self, message):

        self.messages.append({"role": "user", "content": message})
        response = self.llm.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages,
            temperature=0.7,
            max_tokens=500,
            stream=True
        )

        response_text = ""
        for chunk in response:
            if chunk.choices:
                content = chunk.choices[0].delta.content

                if content:
                    print(content, end='', flush=True)
                    response_text += content

                if chunk.usage:
                    self.input_tokens += chunk.usage.prompt_tokens
                    self.output_tokens += chunk.usage.completion_tokens
                    self.total_tokens_used += chunk.usage.total_tokens

        print()  # Print a newline after the response is complete
        self.messages.append({"role": "assistant", "content": response_text})

        self.summarize_messages()

        return response_text

    def chat(self):
        encoding = tiktoken.get_encoding("cl100k_base")
        self.iteration += 1
        while True:
            user_input = input(
                "Ask me anything (Type 'quit' to exit): ").strip().lower()

            if user_input == 'quit':
                print("Exiting the chatbot. Goodbye!")
                break

            tokens_count = len(encoding.encode(user_input))
            if tokens_count > 1000:
                print(
                    f"Your input is too long ({tokens_count} tokens). Please limit your input to 1000 tokens.")
                continue
            bot_answer = self.bot_response(user_input)

    def report(self):
        print(f"Input tokens used in this session: {self.input_tokens}")
        print(f"Output tokens used in this session: {self.output_tokens}")
        for message in self.messages:
            role = message["role"]
            content = message["content"]
            print(f"{role.capitalize()}: {content}\n")
        print(f"Total tokens used in this session: {self.total_tokens_used}")


def main():
    bot = Chatbot()
    bot.chat()
    bot.report()


if __name__ == "__main__":
    main()
