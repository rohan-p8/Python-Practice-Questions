from collections import ChainMap

defaults = {
    'theme': 'black',
    'language': 'Python',
}

settings = {
    'theme': 'white',
}

combined = ChainMap(settings, defaults)

print(combined['theme'])  # Output: white
print(combined['language'])  # Output: Python