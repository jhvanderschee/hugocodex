# Structured data (schema.org JSON-LD)

Every page has one `<script type="application/ld+json">` with an `@graph`, built by
`layouts/_partials/structured_data/` from the page's meta chain and
`data/<lang>/structured_data.yml` (here `data/en/`, `data/es/` and `data/nl/structured_data.yml`). The same meta chain feeds the `<head>` tags,
`llms.txt`, `llms-full.txt`, `meta.json` and every page's Markdown version (`index.md`). Check a build with
`tools/check-structured-data.py <public dir> --base https://hugocodex.org` (0 problems is the goal).

## Part 1: the contract

### Layers, meeting on `@id`

1. The core (`layouts/_partials/structured_data/`): a fixed frame with no site names or
   literals in it. A valid graph comes out even without a yml.
2. `data/<lang>/structured_data.yml`: what makes it rich. One file per language.
3. A page's own JSON-LD in its front matter (`structured_data:`), merged over the graph.

### `@id` conventions

| Node | `@id` |
| --- | --- |
| WebPage | `<page url>` |
| its image | `<page url>#primaryimage` |
| BreadcrumbList | `<page url>#breadcrumb` |
| article (entity `article`) | `<page url>#article` |
| service (entity `service`) | `<page url>#service` |
| WebSite (per language) | `<home of the language>#website` |
| Organization | `<root>/#organization`, logo nested as `<root>/#logo` |
| Person | `<root>/#person/<id>` |

### Files

- `head.html`: the only call from the site (in the site's head partial). Runs the collectors,
  builds the graph, merges the page's own JSON-LD, writes the script. Skips noindex pages.
- `page-meta.html`: returns the page's meta as a dict (title, title_override, headline,
  description, description_source, image, url, dates, lang, noindex). The `<title>`, meta
  description, `og:description` and `og:image` in the site's head partial read it too, so there is one
  chain. Order per field: the front matter overrides (`meta:`, or the key named in
  `mappings.meta_from`: title, description, image, noindex) > the page's own fields
  (`seo_title`, `mappings.headline_from` (also the article's `headline`), `mappings.description_from`, the summary,
  `mappings.image_from`) > `fallbacks:` in the yml > the site's description.
  `title_override` is true when the title came from the overrides (a `<head>` then uses it
  as is); `description_source` is override, field, summary or fallback (a `<head>` may
  shorten a summary, not a written description). Soft hyphens are removed.
- `param.html`: a front matter value by a dotted key (`header.image`), for the mappings.
- `config.html` (the yml of the page's language), `url.html` (an absolute url),
  `image.html` (an ImageObject, with width and height for raster images in the assets).
- `entities/`: one partial per node, each returning a dict (or an empty dict for none):
  organization, person, website, webpage, primaryimage, breadcrumb, article, service.
- `collect/`: collectors. Contract: return `{types, main_entity, entities, organization}`
  (extra `@type`s for the WebPage, its `mainEntity` (a node, or a list of nodes such as the
  Questions of an FAQPage, which then go inline), extra nodes for the graph, additions to the
  Organization in schema.org form). All keys are optional.
- `merge.html`: the merge of the page's own JSON-LD.

### `structured_data.yml`

```yaml
organization:        # type (default Organization), name, legal_name, alternate_name,
                     # description, logo, email, telephone, founding_date, vat_id,
                     # price_range, knows_about, knows_language, area_served, same_as,
                     # founders (person ids), address {street, postal_code, locality,
                     # region, country}, identifiers [{name, value}] (as PropertyValue)
website:             # name, alternate_name, description
fallbacks:           # description, image
exclude: []          # relative permalinks without a graph
full_entities_on: [] # relative permalinks with the organization and persons in full; elsewhere a
                     # compact node (@id, @type, name, url; the organization also its address,
                     # which a LocalBusiness type needs). Without it: in full everywhere.
page_types:          # section -> {entity: article|service, type, author: organization,
                     #   url_from: <front matter key>, area_served}
pages:               # relative permalink -> {type: AboutPage|ContactPage|..., about: [organization|website|<person id>]}
mappings:            # meta_from: <front matter key with the overrides> (default meta),
                     # headline_from, description_from, image_from: [dotted keys, first set wins],
                     # author_from: <key holding a name/id or a list>,
                     # default_author: <person id>, description_strip: <a regular expression
                     # removed from the summary's html before it becomes the description>
collectors:          # <collector name>: all | {sections: [<content sections>]}
                     #   | [<_type names of front matter sections>]
persons:             # a list: {id, name, job_title, description, url, email, telephone,
                     # image, alumni_of, knows_about, knows_language, same_as,
                     # works_for_organization, is_organization}
```

Leave out what has no source. Never use an empty string or a made-up default.
`persons` is a list, not a map, so a CMS can add to it. A person with
`is_organization: true` makes its author links point to `/#organization`. An author
name that is not in `persons` is left out.

Pages that are lists get CollectionPage; others get WebPage, or the `type` given under `pages:`.

### The page's own JSON-LD

```yaml
structured_data:
  structured_data_json: '{"@type": "FAQPage", "@id": "https://www.usecue.com/x/#faq", ...}'
```

`structured_data_json` can also be a list of strings, and `structured_data:` can be a
list of such items. One string is one node, a list of nodes, or an object with `@graph`.
A node whose `@id` is already in the graph replaces that node whole (no merging of
fields) and keeps its place. A node with a new or no `@id` goes at the end. `@context`
is dropped. Broken JSON gives a warning (`warnf`) and is left out: the build never fails on it.

### Where site-specific things go

In this order: the yml, a collector (`collect/<name>-<site>.html`, wired in
`collectors:`), a new entity template (`entities/` + `page_types:`), and finally the
page's own JSON-LD. Never site literals in the core.

## Part 2: hugocodex.org

The core (`layouts/_partials/structured_data/`, minus `collect/`) is a copy of the one of usecue.com
(`usecuewebsite_hugo`, also in `jeroenlampe_hugo2`); improve it there first, then copy it here.
`tools/check-structured-data.py` has two generic fixes that the reference does not have yet: it skips a
page whose canonical points elsewhere (the `simple` output of the products, `/donate/beer/simple/`), and
it url-decodes links before it looks for the file (`/es/empezando/3-añadir-contenido/`). Copy them back.

### Where it is called

- `layouts/_partials/header.html` (every template starts with it) reads page-meta for the `<title>`
  (`<title> | Hugo Codex`, or the `meta.title` override as is), the meta description, `og:title`,
  `og:description` and `og:image`, writes `robots noindex` for pages that are noindex in page-meta, and on
  the html output only (not on `simple`) links the page's `index.md` and calls `structured_data/head.html`.
- Compared to before: titles are the same; `og:image` no longer has a double slash
  (`https://hugocodex.org//uploads/...`); the 30 pages with an empty description (the `branches` test pages
  and others without text) get the site's description; descriptions lose the headings that the summary
  ran together with the text ("Introduction Forms are ..." is now "Forms are ...", `mappings.description_strip`)
  and the cart's form; the home pages keep their description through a `meta: description:` in
  `content/<lang>/_index.md` (the same text as `params.description` in `hugo.yaml`; change both), and
  their `og:description` now has it too (it was the home page's summary); `og:type` is `website` on the
  home pages (it was `article` everywhere).

### Type choices

- **Publisher: Joost van der Schee as a Person.** Hugo Codex has no company behind it, so the
  `/#organization` node is a `Person` (`organization.type: Person`): the publisher of the WebSite and of
  every article. Name, description, `knowsAbout`, `knowsLanguage` and `sameAs` (GitHub, Twitter, LinkedIn)
  are in `organization:`; what only a Person has (`jobTitle`, `alumniOf`, `image`, `worksFor` Usecue) is in
  `publisher:`, added by `collect/publisher-hugocodex.html`. The job title, education, photo and LinkedIn are
  the same as in usecue.com's yml. In full on the home and about pages of each language, elsewhere compact.
  The `@id` keeps the name `#organization`, because the core points every publisher link there.
- **Authors.** `persons:` has one item, `joost` with `is_organization: true`, so `default_author: joost`
  points every article to the publisher node. Posts by someone else carry `author: <name>`; a name that is
  not in `persons:` gives no author in the graph (better none than a wrong one), but it is shown in the
  `.md`. The three posts that are Fenix's own (they were added by Fenix in git and speak for him: "I have
  been building Hugo websites for about half a year") have `author: Fenix`, in all three languages:
  `debugging-hugo`, `base-template` and `using-page-in-shortcodes-cache-issue-be-aware-off`.
- **Posts** (`/blog/`) are `BlogPosting`; the **lessons** (`/getting-started/`) and the **add-ons**
  (`/add-ons/`) are `TechArticle`. Sections are a `CollectionPage`, the about page an `AboutPage` about the
  website, the home page a `WebPage` about the website.
- **No Product.** The donate products ("Buy me a beer", with prices and Stripe/PayPal links) are a demo of
  the webshop add-on as much as a real offer; marking them up as `Product` with `Offer`s could get them
  shown as shopping results. They get a plain `WebPage`.
- The webshop's cart, checkout and payment pages are in `exclude:` (per language): no graph, and `noindex`
  in the `<head>`.

### llms.txt, llms-full.txt, meta.json, index.md

- Per language: `/llms.txt`, `/es/llms.txt`, `/nl/llms.txt`, each with `llms-full.txt` and `meta.json`
  next to it and links to the other languages. Templates `layouts/home.llms.txt`, `home.llmsfull.txt`,
  `home.metajson.json` and `home|section|page.markdown.md`; the page list is `_partials/llms/pages.html`
  (pages, then the lessons in lesson order, the add-ons by title, the blog newest first), the text
  `_partials/llms/page.html`. Labels come from `i18n/*.yaml` (`llms_*`). The site description is
  `fallbacks.llms_description`.
- Shortcodes in the Markdown: `youtube` and `vimeo` become a link to the video; `carousel`,
  `image-gallery`, `cart`, `checkout` and `usecue-payment` go. Shortcode examples (with comment marks) stay.
  Outside code: `[expand]` markers, html comments, scripts, images and tags go, `<a>` becomes a link, `<br>`
  a line break, site links become absolute. A body that opens with an h1 (the home pages) gives the title.
  A new shortcode with text in it needs a line in `llms/page.html`, else it disappears from the Markdown.
- No `index.md` (the `outputs: [html]` cascade in `hugo.yaml`): cart, checkout, paylink, the two search
  pages, the `branches` test pages (they show the breadcrumbs and nested menu) and the product pages of
  the simple webshop (the same products as `/donate/`). The products of `/donate/` have
  `outputs: [html, simple]` in their front matter, so they have none either; `/donate/` itself has one.
- `static/.htaccess` serves `.md` as `text/markdown` and `.md`/`.txt` as UTF-8 (Apache, as on usecue.com).
- RSS and `index.json` (the Lunr search index) are kept in `outputs:`.

### Missing data (fill in the yml when known)

- Fenix: a full name and profiles would make him a `Person` in `persons:` (id `fenix`, name as in
  `author:`), and his posts would get him as author in the graph.
- Posts carry no `lastmod`, so `dateModified` equals `datePublished`.
- No fallback share image: pages without `image:` have no `og:image` and no `#primaryimage`.

### Not built

- A CMS field for `structured_data:`: this site has no CMS configuration in the repository. Pasting
  JSON-LD works when the key is added by hand (tested: an override of an `@id`, a new node, broken JSON,
  the list form and an empty list).
