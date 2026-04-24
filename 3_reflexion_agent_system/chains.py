from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import datetime 
from langchain_core.output_parsers.openai_tools import PydanticToolsParser
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from schema import AnswerQuestion, ReviseAnswer
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro")

#Actor agent prompt

actor_prompt_template = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """you are expert AI researcher.
            Current time: {time}
            
            1.{first_instruction}
            2.Reflect and critique your answer. Be sever to maximize improvement.
            3.After the reflection, **list 1-3 search queries separetly** for researching improvments. Do not include them inside the reflection."""
        ),
        MessagesPlaceholder(variable_name="messages"),
        ("system", "Answer the user's question above using the requirements format.")
    ]
).partial(time=lambda: datetime.datetime.now().isoformat())

first_responder_prompt_template = actor_prompt_template.partial(
    first_instruction= " Provide a detailed ~250 word answer" 
)

output_parser = PydanticToolsParser(tools=[AnswerQuestion])

first_responder_chain = first_responder_prompt_template | llm.bind_tools(tools=[AnswerQuestion],tool_choice='AnswerQuestion')

validator = PydanticToolsParser(tools=[AnswerQuestion])


#Revisor section
revise_instructions = """ Revise your previous answer using the new information
  - you should use the previous critique to add important information to your answer
        - you MUST include numerical citations in your revised answer to ensure it can be verified.
        - Add a "REFERENCE" section to the bottom of your answer(which does not count towards the word limit). In form of:
            - [1] https://example.com
            - [2] https://example.com
  -You should use the previous critique to remove superfluous information from your answer and make sure it is not more than 250 words.
"""


revisor_chain = actor_prompt_template.partial(
    first_instruction= revise_instructions
) | llm.bind_tools(tools=[ReviseAnswer],tool_choice='ReviseAnswer') 



response = first_responder_chain.invoke(
    {
        "messages": [ HumanMessage(content="Write me a blog post on how will agents look like in future 4 years")
            ]}
)

print(response)