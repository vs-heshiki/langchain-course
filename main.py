from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    print("Hello from langchain-course!")

    information = """
    Zenless Zone Zero is a free-to-play action role-playing game developed and published by miHoYo. It was released outside mainland China by HoYoverse. The game is set in the post-apocalyptic city-state of New Eridu, and it centers on disaster zones called Hollows filled with a corrupting energy that can turn living beings into monsters. The player plays as Belle or Wise (also known collectively as Phaethon), two siblings who own a video store as a front for their secret, illegal side hustle as Proxies, guides hired to navigate people safely through the Hollows, all while investigating a catastrophic disaster from eleven years prior to the game's events tied in some way to their missing former teacher.

Zenless Zone Zero was released on Windows, iOS, Android and PlayStation 5 on July 4, 2024.[3] A port for Xbox Series X/S was released on June 6, 2025. It received generally positive reviews from critics, with praise of its gameplay, soundtrack, animation and characters.
    """

    summary_template = """
        given the information {information}, about this game, I want you to create:
        1. A short summary.
        2. Two fun facts about the game.
        """

    summary_template_prompt = PromptTemplate(
        input_variables=["information"], template=summary_template
    )

    #llm = ChatOpenAI(model="gpt-6-luna")
    llm = ChatOllama(model="qwen3.5:4b", temperature=0, reasoning=False)

    chain = summary_template_prompt | llm

    response = chain.invoke(input={"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
