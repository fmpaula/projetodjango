from django.urls import path
from app_cad_usuarios import views
urlpatterns = [
        path('',views.home,name='home'),
        path('usuarios/',views.usuarios,name='listagem_usuarios'),
        path('usuarios/home.html',views.home,name='home'),

]
#rota, view responsavel, nome da referencia
    # usuarios.com/listagem_usuarios
