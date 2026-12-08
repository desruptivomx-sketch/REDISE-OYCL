# Principios de UX

## Diagnóstico

Antes de proponer cambios, escribe:

- **Usuario:** quién es y en qué contexto usa el producto (dispositivo, prisa, frecuencia).
- **Tarea principal:** lo que viene a hacer, en una frase.
- **Fricción:** dónde se detiene, duda o se equivoca hoy.
- **Éxito:** cómo se sabe que la tarea salió bien.

## Arquitectura de información

- Agrupa por lo que la persona busca, no por cómo están organizados los datos o el equipo.
- Nombra las secciones con las palabras del usuario.
- Lo frecuente va a la vista; lo ocasional, a un toque; lo raro, a un menú.
- Menos niveles de navegación es mejor que una jerarquía perfecta.

## Tareas y flujos

- Una acción principal por pantalla, con jerarquía clara.
- Pide solo los datos indispensables y en el momento en que hacen falta.
- Valores por defecto sensatos; recuerda lo que la persona ya eligió.
- No obligues a recordar información de una pantalla anterior: muéstrala.
- En móvil, las acciones frecuentes quedan al alcance del pulgar y con áreas táctiles de al menos 44 × 44 px.

## Feedback

- Toda acción responde de inmediato: estado presionado, carga o resultado.
- Indica qué pasó y qué sigue ("Publicado. Ver entrada").
- Si algo tarda más de un segundo, muéstralo; si tarda más de diez, permite seguir trabajando.
- Los cambios de estado se ven sin depender solo del color.

## Prevención y recuperación de errores

- Evita el error antes de reportarlo: restricciones, formatos guiados, confirmación solo para lo irreversible.
- Prefiere "deshacer" a "¿estás seguro?".
- Un mensaje de error dice qué pasó, por qué y cómo resolverlo, junto al campo afectado.
- No borres lo que la persona escribió cuando falla un envío.

## Estados

Diseña todos, no solo el ideal: carga, vacío, parcial, error, éxito, sin permisos, sin conexión, deshabilitado y con foco. El estado vacío explica qué va ahí y ofrece la primera acción.

## Formularios

- Etiqueta visible siempre; el placeholder no sustituye a la etiqueta.
- Una columna salvo campos naturalmente pareados.
- Valida al salir del campo, no en cada tecla.
- Usa el tipo de entrada y `autocomplete` correctos para el teclado móvil.

## Por producto

- **4myclients:** todo a pocos toques desde la pantalla principal; el dueño decide, no captura.
- **APPCONTYL:** el flujo de publicación tiene los mismos pasos y nombres en todas partes; filtros y estados siempre visibles.
- **Web desruptivo:** el recorrido lleva de la primera impresión al contacto sin callejones sin salida.

Las reglas propias de cada proyecto (`AGENTS.md`, especificaciones) mandan sobre este documento.
