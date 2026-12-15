import mysql.connector
from fastapi import FastAPI

app = FastAPI()

def get_connection():
    connection =  mysql.connector.connect(
        host = "localhost",
        port = 3306,
        user = "root",
        database = "escape_room_db"
    )
    connection.autocommit = True
    return connection

def create_tables():
    ctx = get_connection()
    try:
        cur = ctx.cursor()
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS rooms(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    difficulty VARCHAR(100) NOT NULL,
                    duration_minutes INT NOT NULL,
                    max_players INT NOT NULL,
                    is_active BOOL DEFAULT TRUE
                    );
                    """)
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS teams(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    players_count INT NOT NULL
                    );
                    """)
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS puzzles(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    room_id INT NOT NULL,
                    question VARCHAR(100) NOT NULL,
                    answer VARCHAR(100) NOT NULL,
                    puzzle_type VARCHAR(100) NOT NULL,
                    hint VARCHAR(100) NOT NULL
                    );
                    """)
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS bookings(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    room_id INT NOT NULL,
                    team_id INT NOT NULL,
                    start_time INT NOT NULL,
                    status VARCHAR(100) NOT NULL
                    );
                    """)
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS games(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    booking_id INT NOT NULL,
                    status VARCHAR(100) NOT NULL,
                    time_used INT NOT NULL,
                    hints_used VARCHAR(255) NOT NULL,
                    mistakes INT NOT NULL,
                    solved_count INT NOT NULL,
                    score INT NOT NULL
                    );
                    """)
        cur.execute("""
                    CREATE TABLE IF NOT EXISTS game_puzzles(
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    game_id INT NOT NULL,
                    puzzle_id INT NOT NULL,
                    is_solved BOOL DEFAULT TRUE,
                    hint_used VARCHAR(255) NOT NULL
                    );
                    """)
    finally:
        ctx.close()
        cur.close() 
        
create_tables()
        