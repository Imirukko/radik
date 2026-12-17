import requests
from django.shortcuts import render


def get_all_breeds():
    """Функция GET-запроса, возвращает список всех пород собак."""
    url = "https://dog.ceo/api/breeds/list/all"
    response = requests.get(url)
    data = response.json()
    return list(data["message"].keys())


def get_dog_images(breeds):
    """Функция запроса изображений для списка пород."""
    result = {}
    for breed in breeds:
        url = f"https://dog.ceo/api/breed/{breed}/images/random/3"
        response = requests.get(url)
        data = response.json()
        if response.status_code == 200 and data.get("status") == "success":
            result[breed] = data["message"]
        else:
            result[breed] = []
    return result


def index(request):
    all_breeds = get_all_breeds()
    breeds_input = request.GET.get("breeds", "")
    gallery = {}

    if breeds_input:
        # Разбиваем ввод по запятой и убираем лишние пробелы
        breeds = [b.strip().lower() for b in breeds_input.split(",") if b.strip()]
        gallery = get_dog_images(breeds)

    context = {
        "all_breeds": all_breeds,
        "breeds_input": breeds_input,
        "gallery": gallery,
    }
    return render(request, "dogs/index.html", context)