
from django.urls import path
from .views import giornalistaDetailView, home, articoloDetailView,lista_articoli,index_news, query
app_name = "news"

urlpatterns = [
    path("", home, name="homeview"),
    path("index_news/", index_news, name="index_news"),
    path("lista_articoli/", lista_articoli, name="lista_articoli"),
    path("articoli/<int:pk>", articoloDetailView, name="articolo_detail"),
    path("lista_articoli/<int:pk>", lista_articoli, name="lista_articoli_giornalista"),
    path("giornalista/<int:pk>", giornalistaDetailView, name="giornalista_detail"),
    path("query/", query, name="query"),
]