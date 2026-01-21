from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.llms import FakeListLLM


def run_demo() -> None:
    responses = ["LangChain integration is ready."]
    llm = FakeListLLM(responses=responses)
    prompt = PromptTemplate.from_template("Status update: {topic}.")
    chain = LLMChain(llm=llm, prompt=prompt)
    result = chain.invoke({"topic": "LangChain demo"})
    print(result["text"])


if __name__ == "__main__":
    run_demo()
