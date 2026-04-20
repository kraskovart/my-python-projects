books = []

def add_books():
    title  = input("Введите название книги: ")
    author = input("Введите автора книги: ")
    year = int(input("Введите год выпуска книги: "))
    books.append({"title": title, "author": author, "year": year})

def list_books():
    if not books:
        print("Ой, кажется книги еще не добавлены!")
    else:
        for i, book in enumerate(books):
            print(f"{i + 1}. {book['title']} | {book['author']} | {book['year']}")

def remove_books():
        title = input("Введите название книги, которую хотите удалить: ").lower().strip()
        if not books:
            print ("Книг нет!")
            return
        for i, book  in enumerate(books):
            if book['title'].lower().strip() == title:
                books.pop(i)
                print ("Книга удалена!")

def find_books():
    search_word = input("Введите текст для поиска: ").lower().strip()
    result = []
    for i, book in enumerate(books):
        if (search_word in book['title'].lower()) or (search_word in book['author'].lower()):
            result.append(f"{book['title']} - {book['author']}")
    if result:
        for item in result:
            print(item)
    else:
        print("Ничего не найдено!")

def stats_books():
    if not books:
        print ('Библиотека пуста!')
        return
    print("Всего книг: ", len(books))
    uniq_authors = set([book['author'] for book in books])
    print("Уникальных авторов: ", len(uniq_authors))
    average_year = sum([book['year'] for book in books])/len(books)
    print(average_year)

def main():
    print("Добро пожаловать в библиотеку!")
    while True:
        ask = input("Доступные команды: add, list, remove, find, stats, exit: ").lower().strip()
        if ask == "add":
            add_books()
        elif ask == "list":
            list_books()
        elif ask == "remove":
            remove_books()
        elif ask == "find":
            find_books()
        elif ask == "stats":
            stats_books()
        elif ask == "exit":
            print("До свидания!")
            break

if __name__ == "__main__":
    main()