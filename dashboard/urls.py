from rest_framework.routers import DefaultRouter
from .views import ProyectoViewSet


 ### modulariza las rutas de la app, mantiene el código ordenado y facilita la escalabilidad. ###
router = DefaultRouter()
router.register(r"proyectos", ProyectoViewSet)

urlpatterns = router.urls
