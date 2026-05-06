import Engine


def main():

    # Indicates the status of game.
    running = True

    # Setting limits and checking their types.
    while True:
        user_input = input('Введите через пробел минимальное и максимальное числа: ')
        if Engine.Number.check_types(user_input):
            start, stop = (int(i) for i in user_input.split())
            break
        else:
            print('Пожалуйста, повторите ввод')
    
    # Generating random number.
    answer = Engine.Number.generate_number(start=start, stop=stop)
    
    while running:
        while True:
            guess = input('Введите ваш ответ: ')
            if Engine.Number.check_type(guess):
                guess = int(guess)
                break
            else:
                print('Попробуйте снова')

        if Engine.Number.check_answer(guess, answer):
            running = False
        else:
            continue
        

if __name__ == '__main__':
    main()
