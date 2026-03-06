# User Stories y Features

## Épica A - Inventario

### US-INV-01
**Como** administrador, **quiero** crear productos con SKU, costo, precio y stock, **para** controlar disponibilidad y margen por reloj.

**Criterios de aceptación**
- Se puede registrar nombre, SKU único, marca, costo, precio y stock inicial.
- El sistema evita SKU duplicado.
- El producto aparece en listado de inventario.

### US-INV-02
**Como** administrador, **quiero** ver el valor total del inventario, **para** conocer el capital inmovilizado.

**Criterios de aceptación**
- Se muestra suma de stock total.
- Se muestra suma de costo * stock por producto.

### Feature sugerida siguiente
- Alertas automáticas de stock bajo por umbral.

---

## Épica B - Pedidos

### US-ORD-01
**Como** vendedor, **quiero** registrar pedidos desde Instagram o WhatsApp, **para** no perder oportunidades de venta.

**Criterios de aceptación**
- Se registra canal, cliente, contacto, producto y cantidad.
- El pedido se guarda con estado inicial "pendiente".

### US-ORD-02
**Como** vendedor, **quiero** cambiar el estado de un pedido a completado, **para** convertirlo en venta y descontar stock automáticamente.

**Criterios de aceptación**
- Al completar pedido, se crea registro de venta.
- Se descuenta stock del producto.
- Si no hay stock suficiente, el sistema no completa.

### Feature sugerida siguiente
- Flujo de estados: pendiente -> confirmado -> enviado -> entregado/cancelado.

---

## Épica C - Ventas y rentabilidad

### US-SAL-01
**Como** administrador, **quiero** registrar ventas directas, **para** tener ingresos actualizados por canal.

**Criterios de aceptación**
- Permite elegir producto, cantidad, canal y precio de venta.
- Descuenta stock al guardar venta.

### US-SAL-02
**Como** administrador, **quiero** ver utilidad bruta por venta y total acumulada, **para** medir rentabilidad del negocio.

**Criterios de aceptación**
- Cada venta muestra utilidad calculada.
- El dashboard muestra utilidad total acumulada.

### Feature sugerida siguiente
- Integrar gastos operativos para pasar de utilidad bruta a utilidad neta.

---

## Épica D - Reportes y decisiones

### US-REP-01
**Como** administrador, **quiero** ver métricas clave en un dashboard, **para** tomar decisiones de compra y marketing.

**Criterios de aceptación**
- Se muestran: stock total, capital en inventario, ventas acumuladas, utilidad bruta y pedidos pendientes.

### US-REP-02
**Como** administrador, **quiero** exportar reportes a CSV, **para** analizar resultados fuera del sistema.

**Criterios de aceptación**
- Exporta inventario, pedidos y ventas por rango de fechas.

### Feature sugerida siguiente
- Reporte automático semanal por correo/WhatsApp.

---

## Roadmap de features (prioridad)
1. Estados avanzados de pedido.
2. Alertas de stock bajo.
3. Exportación CSV.
4. Filtros por periodo/canal.
5. Fotos y catálogo visual.
6. Usuarios y roles.
7. Integración WhatsApp Business API.
8. Integración pagos y logística.
