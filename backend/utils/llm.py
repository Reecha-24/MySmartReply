from google import genai
class Llm:
    def __init__(self):
        self.client = genai.Client()
        self.key = "123245678"

    async def response(self,req):
        s="\n".join(req)
        Prompt=f"""
            given the set of messages provide me 3  most probable responses in this format
            response_format
            [response1,response2,response3]
            don't output anything other than this follow strictly this format
            input={s}
        """

        result= self.client.models.generate_content(
            model="gemini-3.5-flash",
            contents=Prompt
        )
        print(result.text)
        return result.text

model=Llm()