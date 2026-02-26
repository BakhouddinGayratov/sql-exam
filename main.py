import  psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="exam_sql",
        user="postgres",
        password="admin",
        host="localhost",
        port=5432
    )



def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS car_types(
        id SERIAL PRIMARY KEY,
        name varchar(50)
    )
    ''')


    cursor.execute('''
    CREATE TABLE IF NOT EXISTS cars(
        id SERIAL PRIMARY KEY,
        name varchar(50),
        type_id int references car_types(id) on delete cascade,
        year int,
        price integer,
        is_sold BOOLEAN DEFAULT FALSE
    )
    ''')


    cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers(
            id SERIAL PRIMARY KEY,
            full_name varchar(100),
            phone varchar(20)
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales(
            id SERIAL PRIMARY KEY,
            car_id int references cars(id) on delete cascade,
            customer_id int references customers(id) on delete cascade,
            sales_date date
    )
    ''')


    connection.commit()
    print("Barcha jadvallar yaratildi !")
    connection.close()



# create_tables()



def add_car_type(name):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    insert into car_types(name)
    values (%s)""", (name,))

    connection.commit()
    connection.close()


# add_car_type('Bmw')
# add_car_type('GM')
# add_car_type('Porsche')



def add_car(name,type_id,year,price):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    insert into cars(name,type_id,year,price)
    values (%s,%s,%s,%s)""", (name,type_id,year,price))

    connection.commit()
    connection.close()


# add_car('Malibu 2', 2, 2024, 30000)
# add_car('Mercedes Benz G Class SUV', 3, 2020, 300000)
# add_car('BMW M5 Competition', 2, 2023, 120000)




def add_customer(full_name,phone):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    insert into customers(full_name,phone)
    values (%s,%s)""", (full_name,phone))

    connection.commit()
    connection.close()


# add_customer('Farhod', 998901234567)


def get_all_cars():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
    select * from cars
    """)
    data = cursor.fetchall()
    print("------Mashinalar======")
    for car in data:
        answer = f"ID:{car[0]}\nNAME:{car[1]}\nType ID:{car[2]}\nYear:{car[3]}\nPrice:{car[4]}\nIs-Sold:{car[5]}\n ----------------"
        print(answer)

# get_all_cars()



def get_all_cars_if():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
    select * from cars where is_sold = false
    """)
    data = cursor.fetchall()
    print("------Mashinalar======")
    for car in data:
        answer = f"ID:{car[0]}\nNAME:{car[1]}\nType ID:{car[2]}\nYear:{car[3]}\nPrice:{car[4]}\nIs-Sold:{car[5]}\n ----------------"
        print(answer)

# get_all_cars_if()


def update_price(p,i):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    update cars 
    set price = %s 
    where id = %s
    """, (p,i))

    connection.commit()
    connection.close()

# update_price(33000,1)



def delete_car(id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    delete from cars 
    where id = %s
    """, (id,))

    connection.commit()
    connection.close()

# delete_car(3)


def search_car(name,price1,price2):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT * FROM cars
    WHERE name ILIKE %s
    AND price BETWEEN %s AND %s
    AND is_sold = false;
    """, (f"%{name}%",price1,price2))
    data = cursor.fetchall()
    print("------Qidirgan Mashinangiz======")
    for car in data:
        answer = f"ID:{car[0]}\nNAME:{car[1]}\nType ID:{car[2]}\nYear:{car[3]}\nPrice:{car[4]}\nIs-Sold:{car[5]}\n ----------------"
        print(answer)

    connection.commit()
    connection.close()

# search_car('Malibu',30000,40000)


def sell_car(car_id, customer_id):
    connection = get_connection()
    cursor = connection.cursor()


    cursor.execute("""
        SELECT is_sold
        FROM cars
        WHERE id = %s
        FOR UPDATE
    """, (car_id,))

    result = cursor.fetchone()

    if result is None:
        print("Mashina topilmadi")
        return

    if result[0] is False:
        cursor.execute("""
            INSERT INTO sales(car_id, customer_id)
            VALUES (%s, %s)
        """, (car_id, customer_id))

        cursor.execute("""
            UPDATE cars
            SET is_sold = TRUE
            WHERE id = %s
        """, (car_id,))

        connection.commit()
        print("Mashina sotildi")

    else:
        print("Mashina allaqachon sotilgan")

    connection.close()

# sell_car(1,1)


def create_view():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE OR REPLACE VIEW sales_view AS
    SELECT
        c.name        AS car,
        ct.name       AS type,
        c.price,
        cu.full_name  AS customer,
        s.sales_date
    FROM sales s
    JOIN cars c       ON c.id = s.car_id
    JOIN car_types ct ON ct.id = c.type_id
    JOIN customers cu ON cu.id = s.customer_id;

    """,)

    connection.commit()
    connection.close()


# create_view()




def view():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    select * from sales_view
    """,)

    data = cursor.fetchall()

    for car in data:
        answer = f"----------------\nCar:{car[0]}\nType:{car[1]}\nPrice:{car[2]}\nCustomer:{car[3]}\nSales Date:{car[4]}\n----------------"
        print(answer)


    connection.commit()
    connection.close()

view()