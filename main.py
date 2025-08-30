from queue  import Queue
import uuid

# Завдання 1: Створення та обробка черги заявок
# Створити чергу заявок

queue = Queue()

def generate_request():
    '''Створити нову заявку
        Додати заявку до черги'''
    request = "Request " + str(uuid.uuid4())
    queue.put(request)
    print(f"Request added: {request}")
    return request

def process_request():
    '''Якщо черга не пуста:
        Видалити заявку з черги
        Обробити заявку
    Інакше
        Вивести повідомлення, що черга пуста'''
    if not queue.empty():
        request = queue.get()
        print(f"Processing {request}")
        # Тут можна додати логіку обробки заявки
    else:
        print("Queue is empty, no requests to process.")
    return
def show_queue_state():
    '''Показати поточний стан черги'''
    if queue.empty():
        print("Queue is empty.")
    else:
        print("===Current queue state==")
        print(f"Number of requests in queue: {queue.qsize()}")
        # Виведення всіх елементів черги (не видаляючи їх)
        print("Requests in queue:")
        temp_list = []
        while not queue.empty():
            item = queue.get()
            print(item)
            temp_list.append(item)
        for item in temp_list:
            queue.put(item)
    return

if __name__ == "__main__":
    '''Головний цикл програми:
        Поки користувач не вийде з програми:
            Виконати generate_request() для створення нових заявок
            Виконати process_request() для обробки заявок'''
    while True:
        command = input("Enter 'g' to generate a request, 'p' to process a request, "
        "'s' to show queue state or 'q' to quit: ").strip().lower()
        if command == 'g':
            generate_request()
        elif command == 'p':
            process_request()
        elif command == 's':
            show_queue_state()
        elif command == 'q':
            print("Exiting the program.")
            break
        else:
            print("Invalid command. Please enter 'g', 'p', 's', or 'q'.")
