import pyttsx3
import speech_recognition as sr
from google import genai
import os
from dotenv import load_dotenv


# translations, english, hindi, tamil

# Booking, Seeing the hotel info about rooms availability, 
# updation of hotel info after booking---> CRUD operation

from db_manager import initialize_database, get_all_hotel_info, get_hotel_info, book_room
from translator_1 import translate_text


load_dotenv()


gemini_api_key = os.getenv("GEMINI_API_KEY")
initialize_database()

client = genai.Client(api_key=gemini_api_key)

def ai_response(prompt, lang='en'):
    """Get response from Gemini AI"""
    translated_prompt= translate_text(prompt, dest_language='en')
    response_text=""
    
    if "room types" in  translated_prompt or "available rooms" in translated_prompt or "prices" in translated_prompt:
        hotel_info= get_all_hotel_info()
        if hotel_info:
            response_text="We have the following room types available: "
            for room_type, price, availability in hotel_info:
                response_text+= f"{room_type} at Rs.{price}/night, with {availability} rooms available. "
        else:
            response_text= "Sorry, we don't have any room information available at the moment."
    elif "make a reservation" in translated_prompt:
        response_text= "Certainly! To book the room, I'll need your name, desired room type, number of rooms, check-in date and check-out date."       
    elif "book" in translated_prompt and "room" in translated_prompt:
        try:
            user_name= input("Full Name: ")
            room_type= input("Room type: ")
            num_rooms= input("Number of rooms: ")
            check_in_date= input("Check-In date(YYYY-MM-DD): ")
            check_out_date= input("Check-Out date(YYYY-MM-DD): ")

            if book_room(user_name, room_type, num_rooms, check_in_date, check_out_date):
                response_text=f"Booking successful for {user_name} for a {room_type} room from {check_in_date} to {check_out_date}."
            else:
                response_text= "Sorry, I couldn't complte the booking."

        except Exception as e:
            response_text= f"Booking Error: {e}"

    else:
        try:
            response = client.models.generate_content(
                model="gemini-2.0-flash-exp", 
                contents= translated_prompt
            )
            response_text=  response.text
        except Exception as e:
            response_text= f"AI error: {e}"
    
    return translate_text(response_text, dest_language=lang)


    

def hotel_chatbot():
    """Text-based hotel chatbot"""
    print("Welcome to our hotel! How can I assist you today?")

    lang_choice= input("Enter desired language(en for English, ta for Tamil, hi for Hindi): ").lower()
    if lang_choice not in ['en', 'ta', 'hi']:
        lang_choice='en'
        print("Invalid language choice. Defaulting to English.")
    

    print(translate_text("Welcome to our hotel! How can I assist you today?", dest_language=lang_choice))
    print(translate_text("You can also interact with our hotel chatbot using voice commands!", dest_language=lang_choice))
    print(translate_text("To start the voice-based chatbot, please say 'start voice' or type 'start voice'.", dest_language=lang_choice))


    
    voice_mode = input(translate_text("Type 'start voice' to use voice messaging, or press Enter to continue with text: ", dest_language=lang_choice)).lower()
    if "start voice" in voice_mode:
        hotel_chatbot_voice(lang_choice)
        return

    while True:
        user_input = input(translate_text("You: ", dest_language=lang_choice))
        if user_input.lower() in [translate_text("exit", dest_language=lang_choice), translate_text("bye", dest_language=lang_choice)] or user_input.lower()=='':
            print(translate_text("Goodbye! Have a great day.", dest_language=lang_choice))
            break
        response = ai_response(user_input, lang=lang_choice)
        print(f"{translate_text("Bot",dest_language=lang_choice)}: {response}")

def speak(text, lang='en'):
    """Convert text to speech"""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def listen(lang='en'):
    """Listen to user voice input and convert to text"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print(translate_text("Listening...", dest_language=lang))
        audio = recognizer.listen(source)
    try:
        user_input = recognizer.recognize_google(audio, language= lang)
        print(f"{translate_text("You said",dest_language=lang)}: {user_input}")
        return user_input.lower()
    except sr.UnknownValueError:
        speak(translate_text("Sorry, I didn't catch that. Please repeat.", dest_language=lang), lang=lang)
        return ""
    except sr.RequestError:
        speak(translate_text("Sorry, there was an issue with the speech recognition service.", dest_language=lang), lang=lang)
        return ""

def hotel_chatbot_voice(lang="en"):
    """Voice-based hotel chatbot"""
    speak(translate_text("Welcome to our hotel! How can I assist you today?", dest_language=lang), lang=lang)
    while True:
        user_input = listen(lang)
        if user_input.lower() in [translate_text("exit", dest_language=lang_choice), translate_text("bye", dest_language=lang_choice)] or user_input.lower()=='':
            speak(translate_text("Goodbye! Have a great day.", dest_language=lang), lang=lang)
            break
        if user_input: 
            response = ai_response(user_input, lang=lang)
            speak(response, lang)


if __name__ == "__main__":
    hotel_chatbot()