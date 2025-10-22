def get_num_words(book_text):
    word_list = book_text.split()
    return len(word_list)


def get_num_letter(book_text):
    lower_case_text = book_text.lower()
    print(lower_case_text)

    letter_dict = {
        "a": 0,
        "b": 0,
        "c": 0,
        "d": 0,
        "e": 0,
        "f": 0,
        "g": 0,
        "h": 0,
        "i": 0,
        "j": 0,
        "k": 0,
        "l": 0,
        "m": 0,
        "n": 0,
        "o": 0,
        "p": 0,
        "q": 0,
        "r": 0,
        "s": 0,
        "t": 0,
        "u": 0,
        "v": 0,
        "w": 0,
        "x": 0,
        "y": 0,
        "z": 0,
        "æ": 0,
        "â": 0,
        "ê": 0,
        "ë": 0,
        "ô": 0,
    }

    for character in lower_case_text:
        if character == "a":
            letter_dict["a"] += 1
        elif character == "b":
            letter_dict["b"] += 1
        elif character == "c":
            letter_dict["c"] += 1
        elif character == "d":
            letter_dict["d"] += 1
        elif character == "e":
            letter_dict["e"] += 1
        elif character == "f":
            letter_dict["f"] += 1
        elif character == "g":
            letter_dict["g"] += 1
        elif character == "h":
            letter_dict["h"] += 1
        elif character == "i":
            letter_dict["i"] += 1
        elif character == "j":
            letter_dict["j"] += 1
        elif character == "k":
            letter_dict["k"] += 1
        elif character == "l":
            letter_dict["l"] += 1
        elif character == "m":
            letter_dict["m"] += 1
        elif character == "n":
            letter_dict["n"] += 1
        elif character == "o":
            letter_dict["o"] += 1
        elif character == "p":
            letter_dict["p"] += 1
        elif character == "q":
            letter_dict["q"] += 1
        elif character == "r":
            letter_dict["r"] += 1
        elif character == "s":
            letter_dict["s"] += 1
        elif character == "t":
            letter_dict["t"] += 1
        elif character == "u":
            letter_dict["u"] += 1
        elif character == "v":
            letter_dict["v"] += 1
        elif character == "w":
            letter_dict["w"] += 1
        elif character == "x":
            letter_dict["x"] += 1
        elif character == "y":
            letter_dict["y"] += 1
        elif character == "z":
            letter_dict["z"] += 1

    #    elif character == "æ":
    #         letter_dict["æ"] += 1
    #   elif character == "â":
    #        letter_dict["â"] += 1
    #   elif character == "ê":
    #       letter_dict["ê"] += 1
    #    elif character == "ë":
    #       letter_dict["ë"] += 1
    #   elif character == "ô":
    #      letter_dict["ô"] += 1

    return letter_dict


def sort_on(items):
    return items["num"]


def sort_letter_count(letter_dict):
    letter_dict_list = []

    for letter in letter_dict:
        single_letter_dict = {"char": "", "num": 0}
        single_letter_dict["char"] = letter
        single_letter_dict["num"] = letter_dict[letter]

        letter_dict_list.append(single_letter_dict)

    letter_dict_list.sort(reverse=True, key=sort_on)

    return letter_dict_list
