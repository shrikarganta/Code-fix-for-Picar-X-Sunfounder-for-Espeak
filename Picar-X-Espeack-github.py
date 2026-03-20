import pyttsx3

def initialize_engine():
    """ Sets up the speech engine and returns it. """
    engine = pyttsx3.init()
    
    # Let's tweak the settings so it doesn't sound like a 1980s robot
    engine.setProperty('rate', 150)    # Speed: 200 is average, 150 is a bit more relaxed
    engine.setProperty('volume', 0.9)  # Loudness: 0.0 to 1.0
    
    return engine

def talk_to_me(text):
    """ The main function to make the computer speak. """
    # Fire up the engine inside the function
    bot = initialize_engine()
    
    try:
        print(f"Computer is saying: {text}")
        bot.say(text)
        bot.runAndWait() # This is crucial—it pauses the code until it finishes talking
    except Exception as e:
        print(f"Whoops, something went sideways: {e}")

# --- Testing it out ---
if __name__ == "__main__":
    # You can call this whenever you want the script to speak!
    msg = "Hey there! I am officially up and running with eSpeak."
    talk_to_me(msg)