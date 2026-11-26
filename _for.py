# for statement

def use_copy():
    words = ['man', 'woman', 'sister', 'brother']
    for w in words:
        print (w, len(w))


    # هیچ وقت روی مجموعه اصلی پیمایش نکنیم. چون ممکنه با دستکاری هر عضو، حذف یا افزودن، 
    # وضعیت مجموعه، در حین پیمایش عوض بشه و بخاطر تغییر اندیس، یک عضو دوبار دیده بشه 
    # یا از روی یک عضو کلا بپره
    users = {'mohammad':'active', "Sara":'active', 
            "morteza": 'inactive', "shahaab":'active'}
    # strategy: iterate over a COPY
    for member, status in users.copy().items(): # بعد از copy پرانتز را فراموش کردم. اون یک تابعه
        if status == 'inactive':
            del users[member] # با اینکه یک کپی رو داریم پیمایش می‌کنیم، داره از مجموعه اصلی حذف می‌کنه

    # strategy: create a new collection
    for  member, status in users.items():
        if status == 'active': # `is` برای string literal ها استفاده نمی شه. فقط ==
            print (member)