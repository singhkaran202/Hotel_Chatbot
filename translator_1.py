from deep_translator import GoogleTranslator

# ai-> english
# write in tamil/hindi---> translator(prompt translation)
# ai will give output in english----> translator(response translation)

def translate_text(text, src_language='auto', dest_language='en'):
    
    try:
        translator = GoogleTranslator(source=src_language, target=dest_language)
        translated_text = translator.translate(text)
        return translated_text
    except Exception as e:
        print(f"Translation error: {e}")
        return text