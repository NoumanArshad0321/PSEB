def format_name(name:str) -> tuple[str,str]:
    words = name.strip().split()

    formated_name = [word.capitalize() for word in words ]
    full_name = " ".join(formated_name)

    intials = ".".join(word[0] for word in formated_name)+"." if formated_name else ""

    print(full_name,intials)


    return



format_name(" muhammad ali  khan ")