from django.http import HttpResponse

def inicio(request):
    return HttpResponse(
        '<h1 style="color: blue; font-size: 60px; font-weight: bold;">Hola, ¿cómo estás?</h1>'
    )
