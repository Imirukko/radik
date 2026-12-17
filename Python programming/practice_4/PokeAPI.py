import requests


def get_first_20_pokemons():
    url = "https://pokeapi.co/api/v2/pokemon?limit=20"
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Ошибка запроса: {response.status_code}")
        return []

    data = response.json()
    names = [pokemon["name"] for pokemon in data["results"]]

    print("Первые 20 покемонов:")
    for i, name in enumerate(names, 1):
        print(f"{i}. {name}")

    return names


def get_pokemon_info(name):
    url = f"https://pokeapi.co/api/v2/pokemon/{name.lower().strip()}"
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Покемон '{name}' не найден (код {response.status_code})")
        return

    data = response.json()

    types = [t["type"]["name"] for t in data["types"]]
    abilities = [a["ability"]["name"] for a in data["abilities"]]

    # В PokeAPI вес в гектограммах (1 = 0.1 кг), рост в дециметрах (1 = 0.1 м)
    weight_kg = data["weight"] / 10
    height_m = data["height"] / 10

    print(f"\nИнформация о покемоне:")
    print(f"Имя: {data['name']}")
    print(f"Тип: {', '.join(types)}")
    print(f"Вес: {weight_kg} кг")
    print(f"Рост: {height_m} м")
    print(f"Способности: {', '.join(abilities)}")


if __name__ == "__main__":
    get_first_20_pokemons()
    pokemon_name = input("\nВведите имя покемона (например, clefairy): ")
    get_pokemon_info(pokemon_name)