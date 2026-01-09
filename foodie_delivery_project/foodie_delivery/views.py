from django.shortcuts import render

# Create your views here.
def app(request):
    return render(request,'foodie_html/index.html')