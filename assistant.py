import os
import queue
import sounddevice as sd
import vosk
import json
import pyttsx3


vosk.SetLogLevel(-1)
model_path = "models/vosk-models-small-en-us-0.15"
model = vosk.Model(model_path)

samplerate = 16000
device = 1

q = queue.Queue()

def callback(indata,frames,time,status):
    if status:
        print(status,flush=True)
    q.put(bytes(indata))   
     
engine = pyttsx3.init()
engine.setProperty("rate",150)
engine.setProperty("volume",1.0)

def speak(text):
    engine.say(text)
    engine.runAndWait()
    
with sd.RawInputStram(samplerate=samplerate,blocksize=8000,device=device,dtype="int16",channels=1,callback=callback):
    recognizer = vosk.KaldiRecognizer(model,samplerate)
    
    print("speak now...")
    speak("I`m ready...")
    
    while True:
        data=q.get()
        if recognizer.AcceptWaveform(data):
            result= json.loads(recognizer.Result())
            user_text= result["text"]
            print("you said:",user_text)
            
            
            if user_text:
                if "hi" in user_text or "hello" in user_text:
                    response = "how can l help you ?"
                elif "how are you " in user_text:
                    response="Iam okey thanks"
                elif "what is you name " in user_text:
                    response="Iam smart assistant"
                elif "close the progming"in user_text:
                    response="good night"
                    speak(response)
                    break
                else:
                    response = "I don`t understand ,can you  be clear"
                print("assistant:",response)
                speak(response)
                    

