# Import the required module for text 
# to speech conversion
import pyttsx3

# init function to get an engine instance for the speech synthesis 
engine = pyttsx3.init()

name = input("Enter Your Name : ")
while True:
    try:
        age = int(input("Enter Your Age "))
        break
    except ValueError as e:
        print(f"{e} :Please Enter Integer Value  ")
# say method on the engine that passing input text to be spoken
if age<=18:
   ( engine.say(f'hey {name} You Can\'t Drive A Car .You Watch Pogo '))
else:
    engine.say(f"Welcome {name} You Can Drive A car Please assign a your Driving LIcence")

# run and wait method, it processes the voice commands. 
engine.runAndWait()
