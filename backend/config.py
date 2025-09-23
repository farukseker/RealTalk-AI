from dotenv import load_dotenv
import os


env = os.getenv
load_dotenv()


GEMINI_API_KEY = env("GEMINI_API_KEY")
