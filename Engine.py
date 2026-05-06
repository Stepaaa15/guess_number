from random import randint

# Decorator that adds 60 '-' signs before implementing of function.
def dash_decorator(func: function) -> function:
    ''''
    Takes function, prints 60 '-' signs and returns functions with given args.
    '''
    def wrapper(*args):
        result = func(*args)
        print('-'*60)
        return result
    return wrapper


class Number:
    '''
    Class with static methods.
    '''
    # Generating random number in range(start, stop).
    @staticmethod
    def generate_number(start: int = 1, stop: int = 100) -> int:
        '''
        Takes limits of number and sets them in the game.
        '''
        return randint(start, stop)
    
    # Checks the posibility of using given limits.
    @dash_decorator
    @staticmethod
    def check_types(user_input: str) -> bool:
        '''
        Takes string with user's limits and checks the possibility of using them.
        Returns boolean value.
        '''
        try:
            start, stop = user_input.split()
        except ValueError:
            print('Должны быть указаны две границы!')
            return False
        else:
            try:
                start = int(start)
                stop = int(stop)
            except TypeError:
                print('Введенные границы должны быть целыми числами!')
                return False
            except ValueError:
                print('Введенные границы должны быть целыми числами!')
                return False
            except Exception as e:
                print(f'Произошла ошибка: {e}')
                return False
            else:
                return True
            
    # Checks the posibility of using given answer.
    @dash_decorator        
    @staticmethod
    def check_type(user_input: int) -> bool:
        '''
        Checks the type of user's guess.
        Returns boolean value.
        '''
        try:
            user_input = int(user_input)
        except TypeError:
            print('Ответ является целым числом!')
            return False
        except ValueError:
            print('Ответ является целым числом!')
            return False
        except Exception as e:
            print(f'Произошла ошибка: {e}')
            return False
        else:
            return True
        
    # Checks user's answer
    @dash_decorator
    @staticmethod
    def check_answer(guess: int, answer: int) -> bool:
        '''
        Matches user's guess with the correct answer.
        Prints if user's guess equals answer, is greater or lower.
        Returns boolean value.
        '''
        if guess == answer:
            print('Все верно, потрясающая интуиция!')
            return True
        elif guess < answer:
            print('Загаданное число больше!')
            return False
        elif guess > answer:
            print('Загаданное число меньше!')
            return False
        return False
