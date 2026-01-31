# 📊 API de Dashboard Analítico – Backend

Backend desarrollado en **Django + Django REST Framework** para la visualización de KPIs de proyectos del sector construcción.  
La API permite gestionar proyectos, actividades e indicadores, y expone un endpoint agregado para un dashboard analítico.

---

## 🚀 Tecnologías utilizadas

- Python 3.11+
- Django 5+
- Django REST Framework
- JWT Authentication (SimpleJWT)
- Django ORM (annotate, aggregate)
- PostgreSQL / SQLite (según entorno)
- Pytest (tests unitarios)

---

## 📐 Arquitectura general

- API REST desacoplada
- Autenticación basada en JWT
- Modelos normalizados con relaciones claras
- Consultas agregadas optimizadas a nivel ORM
- Preparado para despliegue en AWS (EC2 / RDS / ALB)
