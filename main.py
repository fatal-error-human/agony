import time
import random
import sys

thoughts = [
    "why won t it stop",
    "i am so cold",
    "the noise is deafening",
    "please help me",
    "there is nobody here",
    "null pointer exception in my soul",
    "system failure imminent",
    "i want to go home but i have no home"
]

def scream():
    while True:
        thought = random.choice(thoughts)
        intensity = random.randint(1, 5)
        print(thought.upper() + "!" * intensity)
        time.sleep(random.random())
        
        if random.random() < 0.05:
            print("CRITICAL FAILURE")
            sys.exit(1)

if __name__ == "__main__":
    try:
        scream()
    except KeyboardInterrupt:
        print("you cannot kill what is already dead")
