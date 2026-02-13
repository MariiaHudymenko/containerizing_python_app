from googletrans import Translator, LANGUAGES

translator = Translator()

def TransLate(text, lang):
    try:
        translation = translator.translate(text, dest=lang.lower())
        return translation.text
    except Exception as e:
        return f"Error: {str(e)}"

def LangDetect(txt):
    result = translator.detect(txt)
    return f"Detected(lang={result.lang}, confidence={result.confidence})"

def CodeLang(lang):
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Not found"

if __name__ == "__main__":
    txt = "Доброго дня. Як справи?"
    lang = "en"
    print(txt)
    print(LangDetect(txt))
    print(TransLate(txt, lang))
    print(CodeLang("En"))
    print(CodeLang("English"))