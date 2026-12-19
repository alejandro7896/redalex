# Sistema de Diseño — Red Alex

Versión inicial: 1.0

Este documento define la identidad visual de las interfaces públicas y privadas de Red Alex. Es la fuente de verdad para landing pages, dashboards, paneles de nodos, páginas de documentación y futuras herramientas web.

---

## 1. Concepto

La estética de Red Alex debe transmitir cuatro ideas:

1. **Red:** muchos puntos independientes formando un sistema.
2. **Ingeniería:** datos reales, hardware real y decisiones técnicas visibles.
3. **Experimentación:** el proyecto está vivo y evoluciona.
4. **Precisión:** la interfaz debe sentirse ordenada y confiable.

La referencia conceptual no es “hacker/cyberpunk”.

La referencia es un **laboratorio tecnológico moderno con instrumentación elegante**.

### Palabras clave

Sobrio · técnico · preciso · modular · experimental · conectado · limpio · nocturno

---

## 2. Identidad visual

### Fondo principal

`--ra-bg: #080C12`

Negro azulado profundo. Nunca negro puro.

### Superficie principal

`--ra-surface: #0F1620`

Para tarjetas, navegación y bloques principales.

### Superficie elevada

`--ra-surface-elevated: #151E29`

Para modales, tarjetas destacadas o elementos activos.

### Bordes

`--ra-border: #22303D`

Los bordes son importantes para dar estructura sin llenar la interfaz de sombras.

### Texto principal

`--ra-text: #EAF2F8`

### Texto secundario

`--ra-muted: #8FA3B5`

### Acento principal

`--ra-accent: #48D9FF`

Cian limpio. Es el color visual más reconocible de Red Alex.

Debe usarse para:
- botones principales;
- enlaces;
- datos activos;
- pequeños indicadores de red;
- elementos seleccionados.

No debe cubrir grandes superficies.

### Acento secundario

`--ra-accent-2: #8B7CFF`

Violeta frío para visualizaciones secundarias, detalles y estados especiales.

### Estados

- Online / correcto: `#46DFA5`
- Advertencia: `#F3BE5B`
- Error / offline: `#FF6B79`
- Información: usar el cian principal.

---

## 3. Tipografía

La interfaz debe funcionar sin depender obligatoriamente de fuentes externas.

### Texto general

```css
font-family:
    Inter,
    ui-sans-serif,
    system-ui,
    -apple-system,
    BlinkMacSystemFont,
    "Segoe UI",
    sans-serif;
```

### Datos técnicos

Usar tipografía monoespaciada para:

- `RA-GDL-001`
- direcciones técnicas;
- versiones;
- timestamps;
- valores de telemetría;
- endpoints;
- pequeños labels de diagnóstico.

```css
font-family:
    "JetBrains Mono",
    "SFMono-Regular",
    Consolas,
    "Liberation Mono",
    monospace;
```

No usar monospace para párrafos normales.

---

## 4. Escala tipográfica

- Hero: `clamp(2.6rem, 7vw, 5.8rem)`
- H1: `clamp(2rem, 4vw, 3.5rem)`
- H2: `clamp(1.45rem, 3vw, 2.25rem)`
- H3: `1.15rem`
- Body: `1rem`
- Small: `0.875rem`
- Micro label: `0.75rem`

Los títulos deben ser compactos y con peso fuerte.

Evitar títulos gigantes en todas las páginas. El hero es la excepción.

---

## 5. Espaciado

Usar una cuadrícula base de 4/8 px.

Tokens principales:

- `--ra-space-1: 0.25rem`
- `--ra-space-2: 0.5rem`
- `--ra-space-3: 0.75rem`
- `--ra-space-4: 1rem`
- `--ra-space-6: 1.5rem`
- `--ra-space-8: 2rem`
- `--ra-space-12: 3rem`
- `--ra-space-16: 4rem`

La interfaz debe respirar.

No llenar cada espacio vacío con información.

---

## 6. Bordes y radios

- Radio pequeño: `8px`
- Radio normal: `14px`
- Radio grande: `20px`
- Pills: `999px`
- Borde estándar: `1px solid var(--ra-border)`

Las tarjetas no deben parecer burbujas excesivamente redondeadas.

---

## 7. Sombras y brillo

Las sombras deben ser discretas.

El acento cian puede producir un glow tenue únicamente en:

- botón principal;
- indicador online;
- nodo seleccionado;
- algún elemento hero.

Nunca aplicar glow a todo.

El resultado debe seguir viéndose profesional cuando se quite el brillo.

---

## 8. Fondo ambiental

Las páginas pueden utilizar uno o dos gradientes radiales MUY sutiles para sugerir actividad de red.

Ejemplo conceptual:

```css
background:
    radial-gradient(circle at 15% 0%, rgba(72,217,255,.08), transparent 32rem),
    radial-gradient(circle at 90% 10%, rgba(139,124,255,.06), transparent 30rem),
    var(--ra-bg);
```

No usar fondos animados permanentes.

---

## 9. Componentes fundamentales

### Navegación

- Fondo ligeramente transparente.
- Blur discreto.
- Borde inferior.
- Marca a la izquierda.
- Navegación simple.
- Estado de red opcional a la derecha.

### Tarjetas

Deben tener:
- fondo `surface`;
- borde fino;
- radio de 14 px;
- padding generoso;
- hover muy leve si son interactivas.

### Botón primario

Cian, texto muy oscuro.

Debe ser claramente la acción principal.

### Botón secundario

Fondo transparente, borde visible, texto claro.

### Badge de estado

Ejemplos:

`● ONLINE`
`● EXPERIMENTAL`
`● OFFLINE`

El círculo semántico debe tener color; el fondo del badge debe ser discreto.

### Métricas

Una métrica debe mostrar:

1. label pequeño;
2. valor prominente;
3. unidad separada visualmente;
4. contexto opcional.

Ejemplo:

```
TEMPERATURA
24.8 °C
hace 2 min
```

### Identificadores de nodo

Siempre:

`RA-GDL-001`

En monospace, preferentemente dentro de un pequeño chip o label.

---

## 10. Dashboard

El dashboard debe priorizar:

1. Estado general de la red.
2. Nodos online/offline.
3. Últimas mediciones.
4. Alertas.
5. Tendencias.

No llenar la primera pantalla con gráficas.

Antes de añadir una visualización, preguntar:

**¿Qué decisión ayuda a tomar?**

---

## 11. Visualización de datos

Los gráficos deben compartir los mismos colores semánticos.

Sugerencia inicial:

- Temperatura → cian
- Humedad → violeta
- Presión → gris azulado claro
- Batería → verde
- Error/anomalía → rojo

Los ejes deben ser discretos.

Las gráficas deben tener fondo transparente o igual a la tarjeta.

Evitar 3D, sombras agresivas y colores arcoíris.

---

## 12. Mapas

Los nodos deben representarse mediante puntos simples.

Estados:

- verde: online;
- rojo: offline;
- ámbar: advertencia;
- cian: seleccionado.

Para nodos privados, nunca mostrar ubicación exacta públicamente.

---

## 13. Movimiento

Duración estándar:

`160–220 ms`

Usar animaciones solamente para:

- hover;
- focus;
- expansión;
- actualización de estado;
- aparición discreta.

Nada debe “flotar” constantemente.

Respetar:

```css
@media (prefers-reduced-motion: reduce)
```

---

## 14. Iconografía

Preferir iconos lineales simples.

No mezclar cinco librerías de iconos.

Si una interfaz funciona igual de bien con texto, no necesita un icono.

---

## 15. Voz de producto

La interfaz habla como un sistema técnico pero humano.

Preferir:

- “Nodo conectado”
- “Última lectura”
- “Sin datos recientes”
- “Firmware 0.1.0”
- “Recibido hace 3 min”

Evitar:

- “¡Increíble! Tu maravilloso nodo está conectado 🎉”
- lenguaje corporativo vacío;
- tecnicismos innecesarios para usuarios públicos.

---

## 16. Responsividad

Breakpoints orientativos:

- Móvil: `< 640px`
- Tablet: `640–960px`
- Desktop: `> 960px`

En móvil:

- las métricas pasan a una columna;
- las tablas extensas pueden desplazarse horizontalmente;
- la navegación se simplifica;
- los botones principales mantienen altura táctil mínima de 44 px.

---

## 17. Accesibilidad

- Contraste suficiente.
- Nunca depender únicamente del color.
- Focus visible.
- Labels asociados a inputs.
- Botones reales para acciones.
- Links reales para navegación.
- HTML semántico antes que `<div>` para todo.

---

## 18. Reglas de consistencia

Antes de crear un nuevo componente:

1. Buscar si ya existe una clase equivalente en `redalex.css`.
2. Reutilizar tokens.
3. Evitar estilos inline.
4. Evitar colores hardcodeados.
5. Evitar tamaños arbitrarios.
6. Mantener la misma jerarquía tipográfica.

Si se crea un patrón reutilizable, incorporarlo al CSS global y documentarlo aquí.

---

## 19. Personalidad visual resumida

Si una interfaz nueva se ve:

- tecnológica pero tranquila;
- oscura pero legible;
- precisa pero no fría;
- sofisticada pero no pretenciosa;
- experimental pero ordenada;

va por buen camino.

Si parece una terminal hacker de película de 1998, nos pasamos tres pueblos.
