---
title: Formhaven added to the form builder
translationKey: formhaven-added-to-form-builder
date: 2026-12-03
---

The [form builder](/add-ons/form-builder/) used to need CloudCannon or Netlify to send its forms. Now you can also choose [Formhaven](https://formhaven.net/guides/hugo-contact-form), which works on any hosting. Create a form in Formhaven, set `form_engine: formhaven`, paste the form ID into `formhaven_id` and you are done. Spam bots are caught by a hidden honeypot field, and visitors are sent to your `redirect` page after submitting. Happy coding!
