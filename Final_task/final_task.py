import sqlite3
import math


def calculate_distance(lon1, lat1, lon2, lat2):
    R = 6371  # Radius of the Earth in km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


def get_coordinates(connection, cursor, city_name):

    cursor.execute('SELECT longitude, latitude FROM cities WHERE city_name = ?', (city_name,))
    result = cursor.fetchone()

    if result:
        return result
    else:
        print(f'No coordinates found for city {city_name}.')
        longitude = float(input('Please, enter city longitude: '))
        latitude = float(input('Please, enter city latitude: '))

        cursor.execute('''INSERT INTO cities (city_name, longitude, latitude) 
                        VALUES(?, ?, ?)
                        ''', (city_name, longitude, latitude))
        connection.commit()
        print(f'Coordinates for city {city_name} successfully saved in database.')
        return longitude, latitude


def setup_database():
    connection = sqlite3.connect('../cities.db')
    cursor = connection.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS cities(
                ID INTEGER PRIMARY KEY AUTOINCREMENT,
                city_name TEXT NOT NULL,
                longitude REAL NOT NULL,
                latitude REAL NOT NULL
            )''')
    connection.commit()

    return connection, cursor


def close_connection(connection):
    if connection:
        connection.close()


def main():
    print('Welcome to the City Distance Tool!')
    city1 = (input('Please enter city 1 name: ')).strip()
    city2 = (input('Please enter city 2 name: ')).strip()

    connection, cursor = setup_database()

    lon1, lat1 = get_coordinates(connection, cursor, city1)
    lon2, lat2 = get_coordinates(connection, cursor, city2)

    distance = calculate_distance(lon1, lat1, lon2, lat2)

    close_connection(connection)
    print(f'{round(distance)} km')


if __name__ == '__main__':
    main()
