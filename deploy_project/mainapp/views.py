from django.shortcuts import render
from django.conf import settings


def index(request):
    context = {
        'debug': settings.DEBUG,
        'allowed_hosts': settings.ALLOWED_HOSTS,
        'static_root': settings.STATIC_ROOT,
    }
    return render(request, 'mainapp/index.html', context)
