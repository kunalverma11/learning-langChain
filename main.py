import os

from dotenv import load_dotenv


def main():
    print("Hello from learning-langchain!")
    load_dotenv()
    print("Loaded environment variables:")
    for key in ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_API_KEY"]:
        print(f"{key}: {os.getenv(key)}")


if __name__ == "__main__":
    main()
