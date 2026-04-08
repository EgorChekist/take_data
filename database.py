import sqlite3


def create_db(name_table, dictor):
    conn = sqlite3.connect(f'{name_table}.db')
    cursor = conn.cursor()

    cursor.execute(
        f'''
        CREATE TABLE IF NOT EXISTS {name_table} (
        id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL UNIQUE,
        '''+''.join(create_line(dictor)) + ')'
    )

def create_line(listing):
    result_str = ''
    types = {int : 'INTEGER', float : 'FLOAT', bool : 'BOOL', str : 'STRING'}
    for name, typer in listing.items():
        db_type = types[typer]
        result_str += f'{name} {db_type} NOT NULL,\n'
    return result_str[:-2]

def create_insert_request(name_table, data: dict):
    conn = sqlite3.connect(f'{name_table}.db')
    cursor = conn.cursor()

    insert_into = (f'INSERT INTO {name_table} ('
                    + ' ,'.join([key for key in data.keys()])
                    + ') VALUES ('
                    + ' ,'.join([f'"{value}"' for value in data.values()])
                    + ');')
    print(insert_into)

    cursor.execute(insert_into)
    conn.commit()

# data = {
#     'first_name': 'Иван',
#     'last_name': 'Иванов',
#     'phone_number': '+7 012 345 6789',
#     'position': 'Инженер-поддержки',
#     'salary': 140000.01,
#     'is_hire': False,
# }
#
# create_db('employees', {
#     'first_name': str,
#     'last_name': str,
#     'phone_number': str,
#     'position': str,
#     'salary': float,
#     'is_hire': bool
# })
#
# create_insert_request('employees', data)

# create_db('student',{
#     'name' : str,
#     'age' : int,
#     'course' : int,
#     'is_study' : bool,
#     'pocket_money' : float
# })


















