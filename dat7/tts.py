import requests as rq
key="sk-**************************"
resp=rq.post(url="https://api.groq.com/openai/v1/audio/speech",
             
             headers={"Content-Type": "application/json",
                      "Authorization": f"Bearer {key}" },
             json={
         "model": "playai-tts",
        #  Arista-PlayAI//////good and formal
        # Aaliyah-PlayAI//////young
        # Gail-PlayAI
        
        # Quinn-PlayAI
         "voice": "Arista-PlayAI",
         "input": "Mira had her past, ",
         "response_format": "wav"
       }
             
             )
with open("out.wav","wb") as f:
    f.write(resp.content)