import urllib.request
import urllib.parse
import json

def translate_text_api(text, target_lang='te'):
    url = "https://translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=" + target_lang + "&dt=t&q=" + urllib.parse.quote(text)
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read().decode())
            translated_result = "".join([sentence[0] for sentence in data[0] if sentence[0]])
            return translated_result
    except Exception as e:
        return f"Translation Error: {str(e)}"

def run_translator():
    print("--- CodeAlpha Lightweight Language Translator ---")
    print("Type 'exit' to close the application.\n")
    
    lang_map = {"telugu": "te", "hindi": "hi", "tamil": "ta", "french": "fr", "spanish": "es", "english": "en"}
    
    while True:
        text_input = input("Enter text to translate: ").strip()
        if text_input.lower() == 'exit':
            break
        if not text_input:
            continue
            
        print("\nSupported: telugu, hindi, tamil, french, spanish, english")
        target_name = input("Enter target language name: ").lower().strip()
        
        if target_name in lang_map:
            result = translate_text_api(text_input, lang_map[target_name])
            print(f"\n[Original]: {text_input}")
            print(f"[Translated]: {result}\n" + "="*40)
        else:
            result = translate_text_api(text_input, 'te')
            print(f"\n[Translated (Telugu)]: {result}\n" + "="*40)

if __name__ == "__main__":
    run_translator()
