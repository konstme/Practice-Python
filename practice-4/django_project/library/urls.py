from django.urls import include, path

urlpatterns = [
    path('book/', include('catalog.urls', namespace='catalog')),
    path('', include('practice.urls', namespace='practice')),
]
