from kokoro import KPipeline
import soundfile as sd
from IPython.display import Audio,display

text = "hump I am done, you are mine ,all mine"
pipeline=KPipeline(lang_code="a")

generat=pipeline(text=text,voice="jf_alpha")
for i,(gs,ps,audio) in enumerate(generat):
    print(i,gs,ps)
    display(Audio(data=audio, rate=24000,autoplay=i==0))
sd.write("output.wav", audio, 24000)
print("Playback finished!")
