---
title: Formhaven añadido al constructor de formularios
translationKey: formhaven-added-to-form-builder
date: 2026-12-03
---

El [constructor de formularios](/es/complementos/form-builder/) siempre necesitaba CloudCannon o Netlify para enviar los formularios. Ahora también puedes elegir [Formhaven](https://formhaven.net/guides/hugo-contact-form), que funciona en cualquier hosting. Crea un formulario en Formhaven, pon `form_engine: formhaven`, pega el ID del formulario en `formhaven_id` y listo. Un campo honeypot oculto detiene a los bots de spam, y tras enviar el formulario los visitantes van a tu página de `redirect`. ¡Feliz programación!
