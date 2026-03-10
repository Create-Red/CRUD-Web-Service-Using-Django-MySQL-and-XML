from django.urls import path
from . import views

urlpatterns = [
    path("create/", views.create_message),
    path("", views.get_messages),
    path("<int:pk>/", views.get_message),
    path("update/<int:pk>/", views.update_message),
    path("delete/<int:pk>/", views.delete_message),
]