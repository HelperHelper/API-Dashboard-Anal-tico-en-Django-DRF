import pytest
from dashboard.models import Proyecto

@pytest.mark.django_db
def test_crear_proyecto():
    proyecto = Proyecto.objects.create(
        nombre="Edificio A",
        fecha_inicio="2024-01-01",
        avance=50
    )
    assert proyecto.nombre == "Edificio A"
