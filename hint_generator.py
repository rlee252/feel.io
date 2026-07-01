from flask import json

import dictionary


def create_hint (word):
    definition = dictionary.get_definition(word)
    related_words = dictionary.get_related_words_all(word)

    if definition is not None and related_words is not None:
        return {
            "emotion": word,
            "definition": definition.get("extract", "No definition found."),
            "related_words": related_words[:5]
        }
    else:
        return None
    

    
def append_hint_to_json(hint, json_file):
    with open(json_file, 'r+') as file:
        data = json.load(file)
        data.append(hint)
        file.seek(0)
        json.dump(data, file, indent=2)   
   
   


hint = create_hint("anxiety")
append_hint_to_json(hint, "emotions.json")