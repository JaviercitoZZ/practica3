from django.shortcuts import render

# Create your views here.
def saludo(request):
    return render(render, "turismo.html")

def oferta(request):
    return render (render, "contacto.html")

