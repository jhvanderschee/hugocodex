---
title: Formhaven añadido al constructor de formularios
translationKey: formhaven-added-to-form-builder
date: 2026-12-03
---

El [constructor de formularios](/es/complementos/form-builder/) siempre necesitaba CloudCannon o Netlify para enviar los formularios. Ahora también puedes elegir [Formhaven](https://formhaven.net/guides/hugo-contact-form), que funciona en cualquier hosting. Crea un formulario en Formhaven, pon `form_engine: formhaven`, pega el ID del formulario en `to` y listo. Un campo honeypot oculto detiene a los bots de spam, y tras enviar el formulario los visitantes van a tu página de `redirect`.

Formhaven cuesta 1 € por formulario al mes (0,50 € a partir del formulario 11), con un mínimo de 5 € al mes por 5 formularios y 5.000 envíos. No hay plan gratuito, pero puedes probarlo 14 días sin tarjeta de crédito.

Y un extra: Formhaven pertenece a una empresa neerlandesa y guarda los envíos en servidores en Alemania. Los envíos no pasan por ninguna empresa estadounidense, ni siquiera en tránsito: el tráfico va por bunny.net (Eslovenia, solo enrutamiento europeo) y los correos de notificación los envía Scaleway (París). Consulta la [lista de subencargados](https://formhaven.net/legal/subprocessors). En resumen: Formhaven es seguro de usar en la UE.

¡Feliz programación!
