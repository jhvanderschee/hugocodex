---
title: Formhaven toegevoegd aan de formulierbouwer
translationKey: formhaven-added-to-form-builder
date: 2026-12-03
---

De [formulierbouwer](/nl/uitbreidingen/form-builder/) had altijd CloudCannon of Netlify nodig om formulieren te versturen. Nu kun je ook kiezen voor [Formhaven](https://formhaven.net/guides/hugo-contact-form), dat op elke hosting werkt. Maak een formulier aan in Formhaven, zet `form_engine: formhaven`, plak het formulier-ID in `formhaven_id` en klaar. Spambots worden tegengehouden door een verborgen honeypot-veld, en bezoekers gaan na het versturen naar je `redirect`-pagina.

Formhaven kost €1 per formulier per maand (€0,50 vanaf het 11e formulier), met een minimum van €5 per maand voor 5 formulieren en 5.000 inzendingen. Er is geen gratis abonnement, maar je kunt het 14 dagen proberen zonder creditcard.

En de AVG? Formhaven is van een Nederlands bedrijf en slaat inzendingen op servers in Duitsland op, maar elke inzending gaat twee keer langs Cloudflare: één keer op weg naar Formhaven, omdat Cloudflare Formhaven beschermt tegen aanvallen, en één keer als Cloudflare de e-mail met de ingevulde velden verstuurt. Cloudflare is een Amerikaans bedrijf, en Amerikaanse bedrijven kunnen deze gegevens lezen (en doen dat ook) voor allerlei doelen, waaronder het filteren van spam en aanvallen. Formhaven beroept zich hiervoor op het EU-US Data Privacy Framework, maar voor zover ik kon zien is Formhaven daarmee niet AVG-proof. Houd daar rekening mee voordat je het gebruikt voor formulieren die persoonsgegevens verzamelen.

Veel programmeerplezier!
