from django.shortcuts import render, get_object_or_404
from.models import Articolo, Giornalista
#Create your views here.
def home (request):
    articoli=Articolo.objects.all()
    giornalisti=Giornalista.objects.all()
    context = {
        "articoli": articoli,
        "giornalisti": giornalisti
    }
    print(context)
    return render(request, "news/homepage.html", context)

def articoloDetailView(request, pk):
# articolo Articolo.objects.get(pk=pk)
    articolo = get_object_or_404(Articolo, pk=pk)
    context = {"articolo": articolo}
    return render (request, "news/articolo_detail.html", context)

def giornalistaDetailView(request, pk=None):
   
    giornalista = get_object_or_404(Giornalista, pk=pk)
    articoli = Articolo.objects.filter(giornalista=giornalista) 
    context= {
        "giornalista": giornalista,
        "articoli": articoli,
    }
    return render (request, "news/giornalista_detail.html", context)

def lista_articoli (request, pk=None):
    if pk==None:
        articoli=Articolo.objects.all()
        giornalista_selezionato=None
    else:
        giornalista_selezionato = get_object_or_404(Giornalista, pk=pk)
        articoli = Articolo.objects.filter(giornalista=giornalista_selezionato)
        
    context ={
        'articoli': articoli,
        'giornalista_selezionato': giornalista_selezionato
        }
    return render(request, "news/lista_articoli.html", context)

def index_news(request):
    return render (request, "news/index_news.html")

def query(request):
    articoli = Articolo.objects.all()
    context = {
        "articoli": articoli
    }
    return render(request, "news/query.html", context)