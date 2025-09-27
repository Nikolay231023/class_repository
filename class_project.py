import json


class Vehicle:

    def __init__(self, name, mileage):
        self.name = name
        self.mileage = str(mileage)

    def get_vehicle_type(self, wheels):
        if isinstance(wheels, str):
            if wheels == '2':
                print(f'Это мотоцикл марки {self.name}')
            elif wheels == '4':
                print(f'Это автомобиль марки {self.name}')
            else:
                print(f'Я не знаю таких ТС')
        else:
            print(f'Неверный формат данных')


    def get_vehicle_advice(self):
        if self.mileage.isdigit():
            self.mileage = int(self.mileage)
            if self.mileage < 0:
                print(f'Пробег не может быть отрицательным.')
            elif self.mileage <= 50000:
                print(f'Неплохо, {self.name} можно брать!')
            elif self.mileage <= 100000:
                print(f'{self.name} надо внимательно проверить!')
            elif self.mileage <= 150000:
                print(f'{self.name} надо провести полную диагностику!')
            elif self.mileage >150000:
                print(f'{self.name} лучше не покупать')
        else:
            print(f'Не верный формат данных')

    # ==================================================================

# class Basket:
#     _next_id = 1
#
#     def __init__(self, compiler, positions):
#         self._identification = Basket._next_id
#         Basket._next_id += 1
#         self._compiler = compiler
#         self._positions = positions
#
#     @property
#     def identification(self):
#         return self._identification
#
#     @property
#     def compiler(self):
#         return self._compiler
#
#     @property
#     def positions(self):
#         return self._positions
#
#     @positions.setter
#     def positions(self, new_positions):
#         if isinstance(new_positions, dict):
#             self._positions = new_positions
#         else:
#             print('Неверный формат данных')
#
#     def display(self):
#         print(f'ID корзины - {self.identification}')
#         print(f'Составитель корзины - {self.compiler}')
#         if self.positions:
#             print(f'Позиции в корзине:\n{"\n".join(f"\t\t{product} - {price} руб." for product, price in self.positions.items())}')
#             print(self.amount_calculator())
#         else:
#             print(f'Позиции в корзине:\n\t\tКорзина пуста!')
#
#     def amount_calculator(self):
#         my_sum = sum(self._positions.values())
#         return f'\t\tИтого = {my_sum} руб.'
#
#     def clear_basket(self):
#         self._positions.clear()
#         return print("Корзина успешно очищена")
#
#     def save_basket_json_append(self, filename='baskets.json'):
#         try:
#             with open(filename, 'r', encoding='utf-8') as file:
#                 data = json.load(file)
#         except FileNotFoundError:
#             data = []
#         except json.JSONDecodeError:
#             data = []
#
#         basket_info = {
#             'ID корзины': self._identification,
#             'Составитель': self._compiler,
#             'Позиции': self._positions,
#             'Итого': sum(self._positions.values())
#         }
#
#         data.append(basket_info)
#
#         with open(filename, 'w', encoding='utf-8') as file:
#             json.dump(data, file, ensure_ascii=False, indent=4)
#

if __name__ == '__main__':
    vehicle = Vehicle('Ауди', 'a')
    vehicle.get_vehicle_type('а')
    vehicle.get_vehicle_advice()
    print()

    vehicle = Vehicle('БМВ', 60000)
    vehicle.get_vehicle_type('4')
    vehicle.get_vehicle_advice()
    print()

    vehicle = Vehicle('Мерседес', 110000)
    vehicle.get_vehicle_type('2')
    vehicle.get_vehicle_advice()
    print()

    vehicle = Vehicle('Ауди', 150001)
    vehicle.get_vehicle_type('4')
    vehicle.get_vehicle_advice()
    print()

    vehicle = Vehicle('Ауди', 150)
    vehicle.get_vehicle_type('4')
    vehicle.get_vehicle_advice()
    print('==================================================================')

    # ==================================================================
    #
    # basket = Basket('Николай', {'Колбаса': 120, 'Пельмени': 390, 'Хлеб': 30,})
    # basket.display()
    # print()
    # basket.clear_basket()
    # print()
    # basket.display()
    # print()
    # basket.positions = {'Вафли': 250, 'Пряники': 300, 'Кофе': 120}
    # print()
    # basket.display()
    # print()
    #
    #
    # basket_1 = Basket('Вася', {'Чай': 50, 'Варенье': 300, 'Соль': 89,})
    # basket_1.display()
    # print()
    # basket_1.clear_basket()
    # print()
    # basket_1.display()
    # print()
    # basket_1.positions = {'Пончики': 250, 'Мороженное': 300, 'Суп': 120}
    # print()
    # basket_1.display()
    # print()
    #
    # basket.save_basket_json_append()
    # basket_1.save_basket_json_append()



