from django.http import HttpResponse #usado para conseguir enviar um testo de resposta

def teste_view(request):
    return HttpResponse("Essa é a rota teste") #desenvolvendo rota e resposta textual ao acesso

def index_view(request):
    return HttpResponse("essa é a rota home")