import sqlite3


def save_prediction(
    email,
    patient_name,
    age,
    disease,
    result,
    confidence,
    risk
):

    conn = sqlite3.connect(
        "database/users.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO predictions
        (
        user_email,
        patient_name,
        age,
        disease,
        result,
        confidence,
        risk
        )
        VALUES(?,?,?,?,?,?,?)
        """,
        (
            email,
            patient_name,
            age,
            disease,
            result,
            confidence,
            risk
        )
    )

    conn.commit()

    conn.close()


def get_user_predictions(
    email
):

    conn = sqlite3.connect(
        "database/users.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT *
        FROM predictions
        WHERE user_email=?
        ORDER BY id DESC
        """,
        (email,)
    )

    data = cursor.fetchall()

    conn.close()

    return data