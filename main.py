import os

from dotenv import load_dotenv

load_dotenv()


def main():
    print("Hello from langchain-course!")
    print("Your OpenAI API Key is:", os.getenv("OPENAI_APIKEY"))


if __name__ == "__main__":
    main()
