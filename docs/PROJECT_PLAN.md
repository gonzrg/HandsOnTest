# Project Plan - Tienda de relojes (Instagram + WhatsApp)

## 1) Objetivo del proyecto
Construir una plataforma web simple, rápida y escalable para operar una tienda de relojes de gama media, centralizando inventario, pedidos y ventas que nacen en Instagram y WhatsApp.

## 2) Metas de negocio (90 días)
- Reducir errores de inventario a menos de 3% mensual.
- Incrementar la tasa de cierre de pedidos a más de 25%.
- Mantener margen bruto promedio por encima de 40%.
- Elevar ticket promedio con bundles (reloj + correa/accesorios).

## 3) Alcance por fases

### Fase 1 - MVP operativo (Semana 1-2)
- Registro de productos con SKU, costo, precio y stock.
- Registro de pedidos por canal (Instagram / WhatsApp).
- Registro de ventas y cálculo básico de utilidad.
- Tablero con métricas principales.

**Entregable:** sistema funcional para operación diaria.

### Fase 2 - Control comercial (Semana 3-4)
- Estados completos de pedido (pendiente, confirmado, enviado, entregado, cancelado).
- Alertas de stock bajo.
- Historial de cambios de inventario (kardex simple).
- Filtros por fecha, canal y producto.

**Entregable:** trazabilidad y mejor control del embudo.

### Fase 3 - Reportes y automatización (Semana 5-6)
- Exportación CSV de inventario, pedidos y ventas.
- Reporte semanal automático de KPIs.
- Plantillas de mensaje para WhatsApp (confirmación, seguimiento, post-venta).

**Entregable:** operación medible y repetible.

### Fase 4 - Escalamiento (Semana 7-10)
- Gestión de usuarios/roles (admin, vendedor).
- Multi-canal adicional (TikTok/Marketplace/web checkout).
- Integración con pasarela de pago y guía de envíos.

**Entregable:** base para crecimiento sostenible.

## 4) KPIs clave
- Ventas brutas por semana.
- Utilidad bruta por producto y por canal.
- Conversión por canal (pedidos -> ventas).
- Rotación de inventario por referencia.
- Tiempo medio de cierre por pedido.
- % de cancelaciones y motivos.

## 5) Riesgos y mitigación
- **Riesgo:** desorden en codificación SKU.
  - **Mitigación:** convención única SKU-MARCA-MODELO-COLOR.
- **Riesgo:** ventas sin registrar.
  - **Mitigación:** cierre diario con checklist y conciliación.
- **Riesgo:** quiebre de stock en modelos top.
  - **Mitigación:** alertas + reposición por umbral mínimo.

## 6) Backlog priorizado (Top 10)
1. Estados de pedido avanzados.
2. Alertas de stock bajo.
3. Reportes CSV.
4. Dashboard con filtros por periodo.
5. Catálogo con fotos.
6. Roles de usuario.
7. Registro de gastos operativos.
8. Métrica de CAC aproximada por campaña.
9. Integración WhatsApp Business.
10. Integración pagos/logística.

## 7) Cadencia operativa recomendada
- **Diaria:** registrar todos los pedidos y ventas.
- **Semanal:** revisar KPIs, productos de baja rotación y campañas.
- **Mensual:** ajustar precios, margen y reposición por demanda real.
