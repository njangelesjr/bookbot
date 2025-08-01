def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def get_number_of_words(book_text):
    return len(book_text.split())

def count_character_instances(book_text):
    character_count = {}

    # for i in range(len(book_text.split(''))):
    for char in book_text:
        character = char.lower()
        character_instance = character_count.get(character)
        
        if character_instance is None:
            character_count[character] = 0

        character_count[character] += 1

    return character_count

def get_dic_value(e):
    return e["count"]

def sort_list_by_character_count(character_count):
    character_list = []

    for character in character_count:
        if (character.isalpha()):
            character_list.append({
                "character": character,
                "count": character_count[character]
            })

    character_list.sort(reverse=True, key = get_dic_value)
    return character_list
