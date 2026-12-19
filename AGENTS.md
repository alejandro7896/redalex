# AGENTS.md — Red Alex

## Proyecto

Red Alex es una red IoT distribuida y abierta para recopilar, transmitir y visualizar datos del mundo físico.

El proyecto debe mantenerse simple, legible y técnicamente sólido. Evitar sobrearquitectura y dependencias innecesarias.

## Fuente de verdad visual

Antes de crear o modificar cualquier interfaz, plantilla HTML, dashboard, landing page o componente visual, leer y respetar:

`docs/DESIGN_SYSTEM.md`

Los estilos reutilizables viven en:

`backend/app/static/css/redalex.css`

Toda nueva página web debe reutilizar el sistema existente antes de introducir estilos nuevos.

## Reglas de UI

- Mantener una estética tecnológica, elegante y sobria.
- Evitar estética cyberpunk exagerada, “Matrix”, neón excesivo o dashboards saturados.
- Priorizar fondos oscuros neutros, superficies discretas, bordes finos y acentos cian.
- Usar el color secundario violeta solo como apoyo.
- Usar verde, ámbar y rojo únicamente para estados semánticos.
- No crear nuevos colores arbitrarios si ya existe un token equivalente.
- No usar estilos inline salvo una razón concreta.
- No duplicar reglas CSS entre páginas.
- Los identificadores técnicos como `RA-GDL-001`, versiones y telemetría deben usar tipografía monoespaciada.
- Mantener contraste suficiente y estados de foco visibles.
- Diseñar primero para escritorio, pero toda interfaz debe funcionar correctamente en móvil.
- Respetar `prefers-reduced-motion`.
- Las animaciones deben ser sutiles y funcionales, no decorativas.

## Plantillas

Las páginas Flask deben extender, cuando sea posible:

`backend/app/templates/base.html`

Ejemplo:

```jinja2
{% extends "base.html" %}

{% block title %}Nodos · Red Alex{% endblock %}

{% block content %}
...
{% endblock %}
```

## Filosofía visual

Red Alex debe sentirse como:

“Una red científica/ingenieril construida por alguien que realmente opera hardware.”

No debe sentirse como:

- una startup genérica de IA;
- un videojuego cyberpunk;
- un panel de hosting;
- un template Bootstrap sin identidad.

La interfaz debe comunicar precisión, curiosidad, infraestructura y experimentación.
