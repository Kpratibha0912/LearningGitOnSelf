# def format_name(f_name, l_name):
#     return f"{f_name.title()} {l_name.title()}"
#
# print(format_name("prAtiBHa", "KumARi"))

def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

result = is_leap_year(1700)
print(result)