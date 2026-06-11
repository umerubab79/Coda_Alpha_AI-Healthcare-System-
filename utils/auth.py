import sqlite3
import bcrypt


def register_user(
    full_name,
    email,
    password
):

    conn = sqlite3.connect(
        "database/users.db"
    )

    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    try:

        cursor.execute(
            """
            INSERT INTO users(
            full_name,
            email,
            password
            )
            VALUES(?,?,?)
            """,
            (
                full_name,
                email,
                hashed_password
            )
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()


def login_user(
    email,
    password
):

    conn = sqlite3.connect(
        "database/users.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE email=?
        """,
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        stored_password = user[3]

        if bcrypt.checkpw(
            password.encode(),
            stored_password
        ):
            return user

    return None