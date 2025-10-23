import pymysql
from pymysql import Error

class Database:
    def __init__(self, config):
        try:
            self.connection = pymysql.connect(
                host=config['host'],
                user=config['user'],
                password=config['password'],
                database=config['database'],
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor
            )
            print("Database connection established")
        except Error as e:
            print(f"Database connection error: {e}")
            raise
    
    def get_all_heroes(self):
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT * FROM heroes ORDER BY name")
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching heroes: {e}")
            return []
    
    def get_hero_by_name(self, name):
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT * FROM heroes WHERE name = %s", (name,))
            return cursor.fetchone()
        except Error as e:
            print(f"Error fetching hero: {e}")
            return None
    
    def get_hero_by_id(self, hero_id):
        try:
            cursor = self.connection.cursor()
            cursor.execute("SELECT * FROM heroes WHERE id = %s", (hero_id,))
            return cursor.fetchone()
        except Error as e:
            print(f"Error fetching hero: {e}")
            return None
    
    def add_hero(self, hero_data):
        try:
            cursor = self.connection.cursor()
            query = """
            INSERT INTO heroes 
            (name, primary_attr, role, strength, agility, intelligence, 
             health, mana, attack_damage, armor, description, abilities)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            values = (
                hero_data['name'],
                hero_data['primary_attr'],
                hero_data['role'],
                hero_data['strength'],
                hero_data['agility'],
                hero_data['intelligence'],
                hero_data['health'],
                hero_data['mana'],
                hero_data['attack_damage'],
                hero_data['armor'],
                hero_data['description'],
                hero_data['abilities']
            )
            cursor.execute(query, values)
            self.connection.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error adding hero: {e}")
            raise
    
    def update_hero(self, hero_data):
        try:
            cursor = self.connection.cursor()
            query = """
            UPDATE heroes 
            SET name=%s, primary_attr=%s, role=%s, strength=%s, agility=%s, 
                intelligence=%s, health=%s, mana=%s, attack_damage=%s, 
                armor=%s, description=%s, abilities=%s
            WHERE id=%s
            """
            values = (
                hero_data['name'],
                hero_data['primary_attr'],
                hero_data['role'],
                hero_data['strength'],
                hero_data['agility'],
                hero_data['intelligence'],
                hero_data['health'],
                hero_data['mana'],
                hero_data['attack_damage'],
                hero_data['armor'],
                hero_data['description'],
                hero_data['abilities'],
                hero_data['id']
            )
            cursor.execute(query, values)
            self.connection.commit()
        except Error as e:
            print(f"Error updating hero: {e}")
            raise
    
    def delete_hero(self, hero_id):
        try:
            cursor = self.connection.cursor()
            cursor.execute("DELETE FROM heroes WHERE id = %s", (hero_id,))
            self.connection.commit()
        except Error as e:
            print(f"Error deleting hero: {e}")
            raise
    
    def search_heroes(self, search_term):
        try:
            cursor = self.connection.cursor()
            query = "SELECT * FROM heroes WHERE name LIKE %s ORDER BY name"
            cursor.execute(query, (f"%{search_term}%",))
            return cursor.fetchall()
        except Error as e:
            print(f"Error searching heroes: {e}")
            return []
    
    def close(self):
        if self.connection:
            self.connection.close()
            print("Database connection closed")
