from classes import Driver, Autopark, ConnectionDriverToAutopark

autoparks = [
    Autopark(1, "Автоколонна №1"),
    Autopark(2, "Авангард-Транс"),
    Autopark(3, "Центральный таксопарк"),
    Autopark(11, "Автобаза №2"),
]

drivers = [
    Driver(1, "Иванов И.И.", 55000, 1),
    Driver(2, "Петров П.П.", 72000, 1),
    Driver(3, "Сидоров С.С.", 48000, 2),
    Driver(4, "Кузнецов А.В.", 95000, 2),
    Driver(5, "Смирнов К.Д.", 60000, 3),
]

connections = [
    ConnectionDriverToAutopark(1, 1),
    ConnectionDriverToAutopark(1, 2),
    ConnectionDriverToAutopark(2, 3),
    ConnectionDriverToAutopark(2, 4),
    ConnectionDriverToAutopark(3, 5),
    ConnectionDriverToAutopark(3, 1),
    ConnectionDriverToAutopark(11, 4),
]


def task_g1(autoparks, drivers):
    return {
        autopark.name: [
            driver.name for driver in drivers if driver.autopark_id == autopark.id
        ]
        for autopark in autoparks
        if autopark.name.startswith('А')
    }


def task_g2(autoparks, drivers):
    result = []
    for autopark in autoparks:
        max_salary = max(
            (driver.salary for driver in drivers if driver.autopark_id == autopark.id),
            default=None,
        )
        if max_salary is not None:
            result.append((autopark.name, max_salary))
    return sorted(result, key=lambda item: item[1], reverse=True)


def task_g3(autoparks, drivers, connections):
    return sorted(
        (
            (autopark.name, driver.name)
            for autopark in autoparks
            for connection in connections
            if connection.autopark_id == autopark.id
            for driver in drivers
            if driver.id == connection.driver_id
        ),
        key=lambda item: item[0],
    )


def main():
    print('Задание Г1')
    print(task_g1(autoparks, drivers))

    print('\nЗадание Г2')
    print(task_g2(autoparks, drivers))

    print('\nЗадание Г3')
    print(task_g3(autoparks, drivers, connections))


if __name__ == '__main__':
    main()
