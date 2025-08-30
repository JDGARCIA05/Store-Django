# Proyecto CRUD Django - Tienda

1. **Crea un superusuario**
   ```bash
   python manage.py createsuperuser
   ```

2. **Inicia el servidor**
   ```bash
   python manage.py runserver
   ```

3. **Accede a la app en el navegador**
   - [http://127.0.0.1:8000/](http://127.0.0.1:8000/) (Lista de productos)
   - [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) (Panel de administración)

## URLs disponibles

- `/` : Lista de productos
- `/crear/` : Crear producto
- `/producto/<id>/` : Detalle de producto
- `/actualizar/<id>/` : Editar producto
- `/eliminar/<id>/` : Eliminar producto
- `/admin/` : Panel de administración (requiere superusuario)

## Funcionalidades principales
- CRUD completo con CBVs
- Validación de precio > 0
- Filtros y búsqueda en el admin
- Exportación de productos a CSV desde el admin
- Paginación y búsqueda 
- Repositorio para consultas y actualización de stock.
- Servicio disponible para ventas con validación de stock.

