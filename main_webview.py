import webview
import os
from database import Database
from config import DB_CONFIG


class API:
    
    def __init__(self):
        self.db = Database(DB_CONFIG)
    
    def get_heroes(self):
        try:
            heroes = self.db.get_all_heroes()
            result = [self._hero_to_dict(hero) for hero in heroes]
            return result
        except Exception as e:
            print(f"Error fetching heroes: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def get_hero(self, hero_id):
        try:
            hero = self.db.get_hero_by_id(hero_id)
            if hero:
                return self._hero_to_dict(hero)
            return None
        except Exception as e:
            print(f"Error fetching hero: {e}")
            return None
    
    def add_hero(self, hero_data):
        try:
            db_hero_data = {
                'name': hero_data['name'],
                'primary_attr': hero_data['type'],
                'role': hero_data['role'],
                'strength': hero_data.get('strength', 20),
                'agility': hero_data.get('agility', 20),
                'intelligence': hero_data.get('intelligence', 20),
                'health': hero_data['health'],
                'mana': hero_data['mana'],
                'attack_damage': hero_data['damage'],
                'armor': hero_data['armor'],
                'description': hero_data['description'],
                'abilities': hero_data['abilities']
            }
            self.db.add_hero(db_hero_data)
            return {"success": True, "message": "Герой успешно добавлен"}
        except Exception as e:
            print(f"Error adding hero: {e}")
            return {"success": False, "message": str(e)}
    
    def update_hero(self, hero_id, hero_data):
        try:
            db_hero_data = {
                'id': hero_id,
                'name': hero_data['name'],
                'primary_attr': hero_data['type'],
                'role': hero_data['role'],
                'strength': hero_data.get('strength', 20),
                'agility': hero_data.get('agility', 20),
                'intelligence': hero_data.get('intelligence', 20),
                'health': hero_data['health'],
                'mana': hero_data['mana'],
                'attack_damage': hero_data['damage'],
                'armor': hero_data['armor'],
                'description': hero_data['description'],
                'abilities': hero_data['abilities']
            }
            self.db.update_hero(db_hero_data)
            return {"success": True, "message": "Герой успешно обновлен"}
        except Exception as e:
            print(f"Error updating hero: {e}")
            return {"success": False, "message": str(e)}
    
    def delete_hero(self, hero_id):
        try:
            self.db.delete_hero(hero_id)
            return {"success": True, "message": "Герой успешно удален"}
        except Exception as e:
            print(f"Error deleting hero: {e}")
            return {"success": False, "message": str(e)}
    
    def _hero_to_dict(self, hero):
        return {
            'id': hero['id'],
            'name': hero['name'],
            'type': hero['primary_attr'],
            'role': hero['role'] or '',
            'description': hero['description'] or '',
            'health': hero['health'] or 0,
            'mana': hero['mana'] or 0,
            'armor': hero['armor'] or 0,
            'damage': hero['attack_damage'] or '0-0',
            'abilities': hero['abilities'] or '',
            'strength': hero['strength'] or 0,
            'agility': hero['agility'] or 0,
            'intelligence': hero['intelligence'] or 0
        }


def main():
    api = API()
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(current_dir, 'static', 'index.html')
    
    window = webview.create_window(
        'Справочник по Dota 2',
        url=html_path,
        js_api=api,
        width=1400,
        height=900,
        resizable=True,
        background_color='#667eea'
    )
    
    webview.start(debug=True)


if __name__ == "__main__":
    main()
