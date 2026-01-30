from rest_framework import serializers
from .models import Proyecto, Indicador


class ProyectoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Proyecto
        fields = "__all__"

    def validate_fecha_fin(self, value):
        if value and value < self.instance.fecha_inicio:
            raise serializers.ValidationError("La fecha fin no puede ser menor a la fecha inicio.")
        return value


class IndicadorSerializer(serializers.ModelSerializer):
    es_critico = serializers.BooleanField(read_only=True)

    class Meta:
        model = Indicador
        fields = "__all__"
