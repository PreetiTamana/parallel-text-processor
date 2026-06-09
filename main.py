from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama
from langchain_core.runnables import RunnableParallel


llm = ChatOllama(
    model="llama3.2:1b"
)

keyword_prompt = PromptTemplate(
    template = "Extract keywords: \n{text}",
    input_variables = {"text"}
)

summary_prompt = PromptTemplate(
    template = "Generate Summary: \n{text}",
    input_variables = {"text"}
)

parser = StrOutputParser()

keyword_chain = keyword_prompt| llm | parser
summary_chain = summary_prompt| llm | parser

parallel_chain = RunnableParallel(
    keywords = keyword_chain,
    summary = summary_chain
)

result = parallel_chain.invoke(
    {
        "text": "Artificial Intelligence is transforming healthcare by improving diagnosis and automation."
    }
)
print("\nKeywords:")
print(result["keywords"])

print("\nSummary:")
print(result["summary"])