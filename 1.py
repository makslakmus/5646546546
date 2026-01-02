def print_list_recursive(lst, index=0):
    """Рекурсивная функция для вывода элементов списка"""
    if index >= len(lst):
        print("Конец списка")
        return
    print(lst[index])
    print_list_recursive(lst, index + 1)

# Запрашиваем ввод списка у пользователя
print("Введите элементы списка через пробел:")
user_input = input()

# Преобразуем ввод в список чисел
try:
    # Если введены числа
    my_list = list(map(int, user_input.split()))
except ValueError:
    # Если введены строки
    my_list = user_input.split()

print("\nВывод элементов рекурсивно:")
print_list_recursive(my_list)