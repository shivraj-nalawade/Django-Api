from django.http import HttpResponse, JsonResponse
def home_page(request):
    print("Home page requested")
    friends =  [
        'Ankit',
        'Ravi'
    ]
    return JsonResponse(friends, safe=False)