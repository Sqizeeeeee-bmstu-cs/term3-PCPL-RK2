import pytest

import main
from classes import Autopark, ConnectionDriverToAutopark, Driver


@pytest.fixture
def sample_data():
    autoparks = [
        Autopark(1, 'Автопарк'),
        Autopark(2, 'Таксопарк'),
        Autopark(3, 'Автобаза'),
    ]
    drivers = [
        Driver(1, 'Анна', 60_000, 1),
        Driver(2, 'Борис', 55_000, 1),
        Driver(3, 'Вера', 85_000, 2),
    ]
    connections = [
        ConnectionDriverToAutopark(1, 2),
        ConnectionDriverToAutopark(1, 1),
        ConnectionDriverToAutopark(2, 3),
        ConnectionDriverToAutopark(3, 1),
    ]
    return autoparks, drivers, connections


def test_g1_selects_autoparks_starting_with_a(sample_data):
    autoparks, drivers, _ = sample_data

    assert main.task_g1(autoparks, drivers) == {
        'Автопарк': ['Анна', 'Борис'],
        'Автобаза': [],
    }


def test_g2_sorts_maximum_salaries_descending(sample_data):
    autoparks, drivers, _ = sample_data

    assert main.task_g2(autoparks, drivers) == [
        ('Таксопарк', 85_000),
        ('Автопарк', 60_000),
    ]


def test_g3_sorts_driver_connections_by_autopark_name(sample_data):
    autoparks, drivers, connections = sample_data

    assert main.task_g3(autoparks, drivers, connections) == [
        ('Автобаза', 'Анна'),
        ('Автопарк', 'Борис'),
        ('Автопарк', 'Анна'),
        ('Таксопарк', 'Вера'),
    ]
