from django.urls import path

from .views import create_short_link
from .views import redirect_link

urlpatterns = [

    path(
        'api/short-links',
        create_short_link
    ),

    path(
        's/<str:code>',
        redirect_link
    ),
]