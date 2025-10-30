

def get_full_name(name, surname, third_name=''):
    if third_name:
        return f"{name} {third_name} {surname}".title()
    else:
        return f"{name} {surname}".title()