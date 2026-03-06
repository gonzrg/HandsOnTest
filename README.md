# Control de tienda de relojes (Instagram + WhatsApp)

Aplicación web sencilla para manejar:

- Inventario de relojes (costo, precio, stock).
- Pedidos captados por Instagram y WhatsApp.
- Registro de ventas y utilidad bruta.
- Métricas rápidas para toma de decisiones.

## Instalación

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

La app corre en `http://localhost:5000`.

## Flujo recomendado

1. Cargar productos con costo y precio.
2. Registrar pedidos que entren por DM o chat.
3. Marcar pedido como completado cuando se concrete (descuenta inventario automáticamente).
4. Revisar ventas y utilidad por producto/canal.

## Ideas para hacer el negocio exitoso

- Trabaja con `SKU` por modelo + color para evitar errores en entregas.
- Define un porcentaje de margen mínimo por referencia (ej: 40%).
- En WhatsApp usa respuestas rápidas con catálogo y garantía.
- Publica contenido de confianza: videos reales, close-ups, reseñas de clientes.
- Mide cada semana:
  - conversión por canal,
  - rotación por modelo,
  - utilidad bruta total,
  - tiempo medio de cierre de pedido.
- Crea campañas mensuales: "combo reloj + correa" para subir ticket promedio.

## Próximas mejoras sugeridas

- Login con roles (admin / vendedor).
- Carga de fotos por producto.
- Exportación CSV de ventas y pedidos.
- Notificaciones de stock bajo.
- Integración con WhatsApp Business API para crear pedidos desde mensajes.

## Plan de proyecto y roadmap funcional

- Plan detallado: `docs/PROJECT_PLAN.md`
- User stories + features: `docs/USER_STORIES.md`

