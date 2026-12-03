---
title: Formhaven added to the form builder
translationKey: formhaven-added-to-form-builder
date: 2026-12-03
---

The [form builder](/add-ons/form-builder/) used to need CloudCannon or Netlify to send its forms. Now you can also choose [Formhaven](https://formhaven.net/guides/hugo-contact-form), which works on any hosting. Create a form in Formhaven, set `form_engine: formhaven`, paste the form ID into `formhaven_id` and you are done. Spam bots are caught by a hidden honeypot field, and visitors are sent to your `redirect` page after submitting.

Formhaven costs €1 per form a month (€0.50 from the 11th form), with a minimum of €5 a month for 5 forms and 5,000 submissions. There is no free plan, but you can try it for 14 days without a credit card.

What about usage in the EU? Formhaven is run by a Dutch company and stores submissions on servers in Germany, but every submission passes through Cloudflare twice: once on its way to Formhaven, because Cloudflare protects Formhaven against attacks, and once when Cloudflare sends the email with the submitted fields. Cloudflare is an American company and has to actively read the data for filtering spam and preventing attacks. Formhaven relies on the EU-US Data Privacy Framework for this, but as far as I could see, this means Formhaven is not GDPR compliant. So, using it outside of the EU is fine, inside of the EU, you need [another option](https://cms.usecue.com/).

Happy coding!
