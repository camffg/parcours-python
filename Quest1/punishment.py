def do_punishment(first_part, second_part, nb_lines):
    """
    Concatenate two parts into a sentence, clean spaces, ensure it ends with a dot,
    and repeat it nb_lines times in a single long string separated by spaces.
    
    :param first_part: First part of the sentence
    :param second_part: Second part of the sentence
    :param nb_lines: Number of times to repeat the sentence
    :return: A single long string with repeated sentences
    """
    # Remove leading/trailing spaces
    first_clean = first_part.strip()
    second_clean = second_part.strip()
    
    # Concatenate parts with a space
    sentence = f"{first_clean} {second_clean}"
    
    # Ensure it ends with a dot
    if not sentence.endswith("."):
        sentence += "."
    
    # Repeat sentence nb_lines times, separated by spaces
    punishment_text = " ".join([sentence] * nb_lines)
    
    return punishment_text


# Example usage
if __name__ == "__main__":
    result = do_punishment("I will not", "procrastinate in class", 5)
    print(result)

