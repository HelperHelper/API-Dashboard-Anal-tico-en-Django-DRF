from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg, Count, F
from .models import Proyecto, Indicador
from .serializers import ProyectoSerializer, IndicadorSerializer

### Acá se encuentra la capa de presentación(API) y la lógica del negocio (core)
class ProyectoViewSet(ModelViewSet):
    queryset = Proyecto.objects.all()
    serializer_class = ProyectoSerializer
    filterset_fields = ["estado"]
    ordering_fields = ["avance", "fecha_inicio"]

    @action(detail=False, methods=["get"], url_path="dashboard/resumen")
    def resumen_dashboard(self, request):
        proyectos_activos = Proyecto.objects.filter(estado="activo").count()

        promedio_avance = Proyecto.objects.aggregate(
            promedio=Avg("avance")
        )["promedio"]

        top_proyectos = Proyecto.objects.order_by("-avance")[:5]
        top_data = ProyectoSerializer(top_proyectos, many=True).data

        indicadores_criticos = Indicador.objects.filter(valor__lt=F("umbral_minimo"))
        indicadores_data = IndicadorSerializer(indicadores_criticos, many=True).data

        return Response({
            "total_proyectos_activos": proyectos_activos,
            "promedio_avance": promedio_avance,
            "top_5_proyectos": top_data,
            "indicadores_criticos": indicadores_data
        })
