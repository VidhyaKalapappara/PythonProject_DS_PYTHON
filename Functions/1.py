
# . Create a greeter function
#    Define greet(name, lang)
#
#    If lang == "en" → Print: "Hello, {name}!"
#    If lang == "ml" → Print: "നമസ്കാരം, {name}!"
#    If lang == "ar" → Print: "مرحبا، {name}!"
#
#    Try calling the function with different names and languages

def greet(name,lang):
    if lang=="eng":
        print(f"Hello {name}!")
    elif lang=="ml":
        print(f"നമസ്കാരം, {name}!")
    elif lang=="ar":
        print(f"مرحبا، {name}!")

print(greet("vidhya","ar"))
