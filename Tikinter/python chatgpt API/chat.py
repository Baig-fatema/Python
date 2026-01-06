import os
import openai
# print(dir(openai))
openai.api_type=os.getenv("OPENAI_API_KEY")
# response=openai.ChatCompletion.create(
#     model="gpt-3.5-turbo",
#     messages=[
#         {"role":"user","content":"Hi ChatGPT, Say hi back"}
#     ]
# )
# answer=response.choices[0].message.content
prompt = "Write an essay about penguins."
response = openai.Completion.create(
        engine="text-davinci-003",  # or "gpt-3.5-turbo" depending on availability
        prompt=prompt,
        temperature=0.7,
        max_tokens=500,  
        top_p=1.0,
        frequency_penalty=0.0,
        presence_penalty=0.0
)
print(response.choices[0].text.strip())