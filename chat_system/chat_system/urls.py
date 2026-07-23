from django.contrib import admin
from django.urls import path, include
from chat import views as chat_views

urlpatterns = [
    path('', chat_views.chat_ui, name='chat_ui'),
    path('admin/', admin.site.urls),
    path('api/account/', include('users.urls')),
    path('api/chat/', include('chat.urls'))
]
