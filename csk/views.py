from django.http import HttpResponse

def captain(request):
    return HttpResponse("<h1>MS Dhoni is the captain of CSK</h1>")

def vc(request):
     return HttpResponse("<h1> suresh raina is vice captain<h1>")