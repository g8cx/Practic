list = [None] * 6
count = 0


def insert(index, value):
    global count

    if count >= len(list):
        print("Ошибка: массив полон!")
        return False

    if index < 0 or index > count:
        print(f"Ошибка: индекс {index} вне диапазона")
        return False

    # Сдвиг вправо
    for i in range(count, index, -1):
        list[i] = list[i - 1]

    list[index] = value
    count += 1
    return True

insert(0, 100)
insert(1, 300)
insert(1, 200)
insert(0, 50)
insert(2, 150)
insert(5, 400)

print(f"Массив: {list}")
print(f"Факт. размер: {count}")