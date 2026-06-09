from django.http import Http404
from django.shortcuts import render

MOVIES = [
    {
        "id": 1,
        "title": "Inception",
        "year": 2010,
        "genre": "Sci-Fi",
        "description": "A skilled thief enters dreams to steal secrets.",
    },
    {
        "id": 2,
        "title": "The Matrix",
        "year": 1999,
        "genre": "Action",
        "description": "A hacker discovers reality is a simulation.",
    },
    {
        "id": 3,
        "title": "Interstellar",
        "year": 2014,
        "genre": "Drama",
        "description": "A team travels through a wormhole to save humanity.",
    },
]


def home(request):
    return render(request, "home.html", {"movies": MOVIES[:2]})


def movie_list(request):
    return render(request, "movie_list.html", {"movies": MOVIES})


def movie_detail(request, movie_id):
    movie = next((item for item in MOVIES if item["id"] == movie_id), None)
    if movie is None:
        raise Http404("Movie not found")
    return render(request, "movie_detail.html", {"movie": movie})
