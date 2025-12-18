list = [None, None, None, None]
count = 0

def push_back(value):
    global count
    if count < len(list):
        list[count] = value
        count += 1
        print(f"Добавили {value}")
    else:
        print("Массив переполнен!")

def push_front(value):
    global count
    if count < len(list):
        for i in range(count, 0, -1):
            list[i] = list[i-1]
        list[0] = value
        count += 1

push_back(100)
push_back(200)
push_front(50)
push_front(10)
push_back(300)
print(f"Содержимое: {list}")
print(f"Фактический размер: {count}")

