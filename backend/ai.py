from langchain_google_genai import ChatGoogleGenerativeAI
import config

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0.3,
    google_api_key=config.GEMINI_API_KEY
)

__all__: list[str] = ["llm"]