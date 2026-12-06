
        except KeyboardInterrupt:
            print("\n\nПрограмма прервана пользователем.")
            return
        except Exception as e:
            print(f"\n❌import math

def calculatepentagonproperties(side):
    """
    Расчёт площади и периметра правильного пятиугольника.
    P = 5 * a
    S = (5/4)  a^2  cot(pi/5)
    """
    if side <= 0:
        raise ValueError("Длина стороны должна быть положительным числом!")

    # Периметр
    perimeter = 5 * side

    # Площадь: (5/4)  a^2  ctg(pi/5)
    # math.tan(math.pi / 5) - тангенс, котангенс = 1 / тангенс
    area = (5 / 4)  (side  2)  (1 / math.tan(math.pi / 5))

    return perimeter, area


def main():
    print("=" * 50)
    print("Расчёт площади и периметра правильного пятиугольника")
    print("=" * 50)

    while True:
        try:
            # Ввод данных
            side = float(input("\nВведите длину стороны пятиугольника (см): "))

            # Расчёт
            perimeter, area = calculatepentagonproperties(side)

            # Вывод результатов
            print("\n" + "-" * 50)
            print(f"Длина стороны: {side:.2f} см")
            print("-" * 50)
            print(f"Периметр пятиугольника: {perimeter:.2f} см")
            print(f"Площадь пятиугольника:  {area:.2f} см²")
            print("-" * 50)

            # Диалог выхода
            while True:
                choice = input("\nХотите выполнить новый расчёт? (д/н): ").strip().lower()
                if choice in ['д', 'да', 'y', 'yes']:
                    break
                elif choice in ['н', 'нет', 'n', 'no']:
                    print("\nСпасибо за использование программы! До свидания!")
                    return
                else:
                    print("Пожалуйста, введите 'д' для продолжения или 'н' для выхода.")

        except ValueError as e:
            print(f"\n Непредвиденная ошибка: {e}")


if _name == "main_":
    main()