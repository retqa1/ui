import sqlite3

DB_NAME = "AnimalKingdom.db"

ANIMALS = [
    ("Лев", "Ссавець"),
    ("Крокодил", "Плазун"),
    ("Орел", "Птах"),
    ("Морська черепаха", "Плазун"),
    ("Мавпа", "Ссавець"),
]


def create_table(conn):
    """Створює таблицю Animals, якщо її ще немає."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS Animals (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT NOT NULL,
            Type TEXT NOT NULL
        )
        """
    )


def insert_animals(conn):
    """Вставляє записи, лише якщо таблиця порожня (щоб не було дублів)."""
    count = conn.execute("SELECT COUNT(*) FROM Animals").fetchone()[0]
    if count == 0:
        conn.executemany(
            "INSERT INTO Animals (Name, Type) VALUES (?, ?)", ANIMALS
        )
        print(f"Додано записів: {len(ANIMALS)}")
    else:
        print("Таблиця вже містить дані, вставку пропущено.")


def show_animals(conn):
    """Виводить вміст таблиці."""
    print(f"\n{'ID':<4}{'Назва звіра':<20}{'Тип звіра'}")
    print("-" * 38)
    for row in conn.execute("SELECT ID, Name, Type FROM Animals"):
        print(f"{row[0]:<4}{row[1]:<20}{row[2]}")


def main():
    with sqlite3.connect(DB_NAME) as conn:
        create_table(conn)
        insert_animals(conn)
        show_animals(conn)


if __name__ == "__main__":
    main()