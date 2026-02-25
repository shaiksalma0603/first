from django.http import HttpResponse

def captain(request):
    return HttpResponse("<h1>Rohit Sharma is the captain of MI</h1>")

def vc(request):
    return HttpResponse("<h1> hardik pandya is vice captain<h1>")