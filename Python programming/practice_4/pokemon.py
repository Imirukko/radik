import requests


class PokemonTeamManager:
    API_URL = "https://pokeapi.co/api/v2/pokemon/"

    def __init__(self):
        self.team = {}  # словарь: имя покемона -> данные

    def fetch_pokemon(self, name):
        """Получает данные о покемоне с PokeAPI."""
        name = name.lower().strip()
        if name in self.team:
            return self.team[name]

        response = requests.get(f"{self.API_URL}{name}")
        if response.status_code != 200:
            print(f"Покемон '{name}' не найден в PokeAPI (код {response.status_code}).")
            return None

        data = response.json()
        stats = {s["stat"]["name"]: s["base_stat"] for s in data["stats"]}

        pokemon = {
            "name": data["name"],
            "types": [t["type"]["name"] for t in data["types"]],
            "weight": data["weight"] / 10,  # гектограммы -> кг
            "height": data["height"] / 10,  # дециметры -> метры
            "abilities": [a["ability"]["name"] for a in data["abilities"]],
            "hp": stats.get("hp", 50),
            "attack": stats.get("attack", 50),
            "defense": stats.get("defense", 50),
            "speed": stats.get("speed", 50),
        }
        return pokemon

    def add_pokemon(self, name):
        name = name.lower().strip()
        if name in self.team:
            print(f"Покемон '{name}' уже есть в команде.")
            return

        pokemon = self.fetch_pokemon(name)
        if pokemon:
            self.team[name] = pokemon
            print(f"Покемон '{name}' успешно добавлен в команду.")

    def remove_pokemon(self, name):
        name = name.lower().strip()
        if name in self.team:
            del self.team[name]
            print(f"Покемон '{name}' удалён из команды.")
        else:
            print(f"Покемона '{name}' нет в команде.")

    def show_team(self):
        if not self.team:
            print("Команда пуста. Добавьте покемонов!")
            return

        print("\n=== Текущая команда покемонов ===")
        for p in self.team.values():
            print(f"\nИмя: {p['name']}")
            print(f"  Типы: {', '.join(p['types'])}")
            print(f"  Вес: {p['weight']} кг")
            print(f"  Рост: {p['height']} м")
            print(f"  Способности: {', '.join(p['abilities'])}")
            print(f"  Статы -> HP: {p['hp']}, Атака: {p['attack']}, "
                  f"Защита: {p['defense']}, Скорость: {p['speed']}")

    def find_pokemon(self, name):
        name = name.lower().strip()
        if name in self.team:
            p = self.team[name]
            print(f"\nПокемон найден в команде:")
            print(f"  Имя: {p['name']}")
            print(f"  Типы: {', '.join(p['types'])}")
            print(f"  Вес: {p['weight']} кг, Рост: {p['height']} м")
            print(f"  Способности: {', '.join(p['abilities'])}")
            print(f"  Статы -> HP: {p['hp']}, Атака: {p['attack']}, "
                  f"Защита: {p['defense']}, Скорость: {p['speed']}")
            return p
        else:
            print(f"Покемона '{name}' нет в команде.")
            return None

    def battle(self, name1, name2):
        n1 = name1.lower().strip()
        n2 = name2.lower().strip()

        if n1 not in self.team or n2 not in self.team:
            print("Оба покемона должны быть в команде для проведения боя.")
            return

        p1 = self.team[n1].copy()
        p2 = self.team[n2].copy()

        hp1, hp2 = p1["hp"], p2["hp"]
        print(f"\n=== Тренировочный бой: {p1['name']} vs {p2['name']} ===")

        # Кто быстрее — тот атакует первым
        if p1["speed"] >= p2["speed"]:
            first, second = p1, p2
            first_hp, second_hp = hp1, hp2
        else:
            first, second = p2, p1
            first_hp, second_hp = hp2, hp1

        round_num = 1
        while first_hp > 0 and second_hp > 0:
            damage = max(1, first["attack"] - second["defense"] // 2)
            second_hp -= damage
            print(f"Раунд {round_num}: {first['name']} наносит {damage} урона. "
                  f"HP {second['name']}: {max(0, second_hp)}")

            if second_hp <= 0:
                print(f"\n🏆 Победитель: {first['name']}!")
                return

            # Меняем атакующего
            first, second = second, first
            first_hp, second_hp = second_hp, first_hp
            round_num += 1

        print(f"\n Победитель: {first['name']}!")


def main():
    manager = PokemonTeamManager()

    menu = """
=== Менеджер команды Pokémon ===
1. Добавить покемона
2. Удалить покемона
3. Показать команду
4. Найти покемона по имени
5. Провести бой между двумя покемонами
0. Выход
"""

    while True:
        print(menu)
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            name = input("Введите имя покемона (например, pikachu): ")
            manager.add_pokemon(name)
        elif choice == "2":
            name = input("Введите имя покемона для удаления: ")
            manager.remove_pokemon(name)
        elif choice == "3":
            manager.show_team()
        elif choice == "4":
            name = input("Введите имя для поиска: ")
            manager.find_pokemon(name)
        elif choice == "5":
            if len(manager.team) < 2:
                print("Для боя нужно минимум 2 покемона в команде.")
                continue
            n1 = input("Имя первого покемона: ")
            n2 = input("Имя второго покемона: ")
            manager.battle(n1, n2)
        elif choice == "0":
            print("Выход из программы. До встречи!")
            break
        else:
            print("Неверный пункт меню. Попробуйте снова.")


if __name__ == "__main__":
    main()