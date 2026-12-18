def get_num_words(book: str) -> int:
    words = book.split()
    num_words = len(words) 
    
    return num_words

def get_num_chars(book: str) -> int:
    char_count = {}
    for char in book:
        char = char.lower()
        if char not in char_count:
            char_count[char] = 1
        else: 
            char_count[char] += 1
    return char_count

def chars_dict_to_sorted_list(char_occurence: dict[str, int]) -> list[tuple[str, int]]:
    new_list = []
    for key in char_occurence:
        new_list.append(tuple([key, char_occurence[key]]))
    sorted_list = sorted(new_list, key=sort_on, reverse=True)
    return sorted_list

def sort_on(my_tuple: tuple[str, int]) -> int:
    return my_tuple[1]
