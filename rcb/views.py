from django.http import HttpResponse

def captain(request):
    return HttpResponse("<h1>virat kohli is the captain of rcb</h1>")