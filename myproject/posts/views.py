from django.shortcuts import render

# Create your views here.
def Website_Test(request):
    if (request.method == "GET"):
        return render(request, "website_testing.html")