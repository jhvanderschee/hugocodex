---
title: Formhaven added to the form builder
translationKey: formhaven-added-to-form-builder
date: 2026-12-03
---

The [form builder](/add-ons/form-builder/) used to need CloudCannon or Netlify to send its forms. Now you can also choose [Formhaven](https://formhaven.net/guides/hugo-contact-form), which works on any hosting. Create a form in Formhaven, set `form_engine: formhaven`, paste the form ID into `to` and you are done. Spam bots are caught by a hidden honeypot field, and visitors are sent to your `redirect` page after submitting.

Formhaven costs €1 per form a month (€0.50 from the 11th form), with a minimum of €5 a month for 5 forms and 5,000 submissions. There is no free plan, but you can try it for 14 days without a credit card.

And a bonus: Formhaven is run by a Dutch company and stores submissions on servers in Germany. Submissions do not pass through any American company, not even in transit: requests go through bunny.net (Slovenia, EU routing only) and notification emails are sent by Scaleway (Paris). See the [list of subprocessors](https://formhaven.net/legal/subprocessors). In short: Formhaven is safe to use in the EU.

Happy coding!
