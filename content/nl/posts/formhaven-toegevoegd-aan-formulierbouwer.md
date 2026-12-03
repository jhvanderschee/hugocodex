---
title: Formhaven toegevoegd aan de formulierbouwer
translationKey: formhaven-added-to-form-builder
date: 2026-12-03
---

De [formulierbouwer](/nl/uitbreidingen/form-builder/) had altijd CloudCannon of Netlify nodig om formulieren te versturen. Nu kun je ook kiezen voor [Formhaven](https://formhaven.net/guides/hugo-contact-form), dat op elke hosting werkt. Maak een formulier aan in Formhaven, zet `form_engine: formhaven`, plak het formulier-ID in `to` en klaar. Spambots worden tegengehouden door een verborgen honeypot-veld, en bezoekers gaan na het versturen naar je `redirect`-pagina.

Formhaven kost €1 per formulier per maand (€0,50 vanaf het 11e formulier), met een minimum van €5 per maand voor 5 formulieren en 5.000 inzendingen. Er is geen gratis abonnement, maar je kunt het 14 dagen proberen zonder creditcard.

En een bonus: Formhaven is van een Nederlands bedrijf en slaat inzendingen op servers in Duitsland op. Inzendingen komen bij geen enkel Amerikaans bedrijf langs, ook niet onderweg: verkeer loopt via bunny.net (Slovenië, alleen Europese routering) en notificatiemails worden verstuurd door Scaleway (Parijs). Zie de [lijst met subverwerkers](https://formhaven.net/legal/subprocessors). Kortom: Formhaven is veilig te gebruiken in de EU.

Veel programmeerplezier!
