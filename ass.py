igala_dict = {
    "good morning": "ọlọdudu",
    "good afternoon": "ọlọsan",
    "good evening": "ọlọlẹ",
    "thank you": "agba",
    "welcome": "ọlalẹ",
    "well done": "ọlukọlọ",
    "goodbye": "chẹ kọ",
    "father": "atah",
    "mother": "iye",
    "child": "ọma",
    "sibling": "ọmaye",
    "husband": "ọkọ",
    "wife": "ọya",
    "friend": "onuku",
    "water": "omi",
    "food": "ujẹnwu",
    "yam": "uchu",
    "beans": "ẹgwa",
    "rice": "ochikapa",
    "house": "unyi",
}

hausa_dict = {
    "good morning": "ina kwana",
    "good afternoon": "ina wuni",
    "good evening": "barka da yamma",
    "thank you": "na gode",
    "welcome": "maraba",
    "well done": "sannu da aiki",
    "goodbye": "sai an jima",
    "father": "uba",
    "mother": "uwa",
    "child": "yaro",
    "sibling": "dan uwa",
    "husband": "miji",
    "wife": "mata",
    "friend": "aboki",
    "water": "ruwa",
    "food": "abinci",
    "yam": "doya",
    "beans": "wake",
    "rice": "shinkafa",
    "house": "gida",
}

spanish_dict = {
    "good morning": "buenos días",
    "good afternoon": "buenas tardes",
    "good evening": "buenas noches",
    "thank you": "gracias",
    "welcome": "bienvenido",
    "well done": "bien hecho",
    "goodbye": "adiós",
    "father": "padre",
    "mother": "madre",
    "child": "niño",
    "sibling": "hermano",
    "husband": "esposo",
    "wife": "esposa",
    "friend": "amigo",
    "water": "agua",
    "food": "comida",
    "yam": "ñame",
    "beans": "frijoles",
    "rice": "arroz",
    "house": "casa",
}

japanese_dict = {
    "good morning": "ohayou gozaimasu",
    "good afternoon": "konnichiwa",
    "good evening": "konbanwa",
    "thank you": "arigatou",
    "welcome": "youkoso",
    "well done": "otsukaresama",
    "goodbye": "sayounara",
    "father": "otousan",
    "mother": "okaasan",
    "child": "kodomo",
    "sibling": "kyoudai",
    "husband": "otto",
    "wife": "tsuma",
    "friend": "tomodachi",
    "water": "mizu",
    "food": "tabemono",
    "yam": "yamaimo",
    "beans": "mame",
    "rice": "gohan",
    "house": "ie",
}

print("Available languages: Igala, Hausa, Spanish, Japanese")
choice = input("Select a language to translate to: ").strip().lower()

if choice == "igala":
  selected_dict = igala_dict
elif choice == "hausa":
  selected_dict = hausa_dict
elif choice == "spanish":
  selected_dict = spanish_dict
elif choice == "japanese":
  selected_dict = japanese_dict
else:
  selected_dict = None
if selected_dict is not None:
    print(f"\n--- 20 English Words in {choice.capitalize()} ---")
    for english, translation in selected_dict.items():
        print(f"{english.capitalize()} -> {translation}")
else:
    print("NOT FOUND.")
    



