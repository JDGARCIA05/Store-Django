from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductDeleteView,
    ProductUpdateView,
)

urlpatterns = [
    path("", ProductListView.as_view(), name="lista_productos"),
    path("producto/<int:pk>/", ProductDetailView.as_view(), name="detalle_producto"),
    path("crear/", ProductCreateView.as_view(), name="crear_producto"),
    path("eliminar/<int:pk>/", ProductDeleteView.as_view(), name="eliminar_producto"),
    path("actualizar/<int:pk>/", ProductUpdateView.as_view(), name="actualizar_producto"),
]
