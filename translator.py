from googletrans import Translator

# ai-> english
# write in tamil/hindi---> translator(prompt translation)
#ai will give output in english----> translator(response translation)

def translate_text(text, dest_language='en'):
    translator= Translator()
    try:
        translated_text= translator.translate(text, dest=dest_language)
        return translated_text.text
    except Exception as e:
        print(f"Translation error:{e}")
        return text

#python translator.py
# if __name__= '__main__':
#     english_text= "Hello, how are you"
