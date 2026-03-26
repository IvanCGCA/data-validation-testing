import pandas as pd
import sqlite3

def get_data():
    conn = sqlite3.connect('data/database.db')
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    conn.close()
    return df

def validate_negative_amounts(df):
    """Retorna transacciones con montos <= 0"""
    return df[df['amount'] <= 0]

def validate_duplicates(df):
    """Retorna filas duplicadas basándose en user_id y amount"""
    return df[df.duplicated(subset=['user_id', 'amount'], keep=False)]