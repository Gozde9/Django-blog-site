from django.http.response import HttpResponse


def index(request):
    return render(request, "index.html") 


def blogs(request):
    return HttpResponse("blogs")

def blog_details(request):
    return HttpResponse("blog details")
