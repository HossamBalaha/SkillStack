---
name: seo-frontend-optimizer
description: "Implement semantic HTML and structured data for search visibility: crawlability, meta and Open Graph tags, JSON-LD schema, and technical SEO for SPAs. Use this skill when asked to improve a site's technical SEO, implement structured data, fix crawlability issues, optimize meta tags, or make a SPA searchable."
metadata:
  author: Hossam Magdy Balaha
  version: "1.0"
  theme: frontend-ui-ux
tags: [seo, structured-data, json-ld, crawlability, semantic-html]
related: [frontend-ui-ux/accessibility-implementation, frontend-ui-ux/web-performance-optimizer, frontend-ui-ux/pwa-converter]
prerequisites: []
outputs: [html, json, markdown]
difficulty: intermediate
estimated_tokens: 1700
permissions:
  read_files: true
  write_files: true
  network: true
  execute_code: false
language: en
last_reviewed: 2026-12-23
verified_against: []
---

# SEO Frontend Optimizer

## When To Use

- A site needs technical SEO fundamentals implemented.
- Structured data (JSON-LD) needs adding for rich results.
- An SPA's content is invisible to crawlers.
- Meta and Open Graph tags need systematic management.
- Crawlability issues need finding and fixing.

## Workflow

1. Start with semantic HTML: one h1, logical heading structure, real links (a href, not click handlers), and landmark regions — the crawler is a screen reader that buys things.
2. Implement the meta layer per page: unique title (50-60 chars), meta description, canonical URL, and hreflang for alternates.
3. Add Open Graph and Twitter tags for social previews: og:title, og:description, og:image with a 1200x630 default.
4. Add JSON-LD structured data matching the page type: Organization, Product, Article, FAQ, or BreadcrumbList — validated against the schema.
5. Fix crawlability: robots.txt allowing what should be indexed, sitemap.xml current, redirect chains flattened, and no orphan pages.
6. Solve SPA rendering: server-side render or pre-render critical routes; client-only content is invisible until executed.
7. Handle pagination and faceted URLs deliberately: crawlable canonical paths, nofollow on infinite filter permutations.
8. Wire the technical checks into CI: title uniqueness, canonical presence, JSON-LD validity, and sitemap freshness.
9. Measure with the search tools: coverage, rich result eligibility, and Core Web Vitals as the technical SEO scorecard.
10. Review content alignment quarterly: schema types and meta patterns follow the content strategy.

## Inputs

- The site's structure and rendering setup.
- The content types needing schema.
- Search console or crawler access for validation.
- The multilingual scope if any.

## Outputs

- Semantic HTML structure with unique meta per page.
- JSON-LD structured data validated per page type.
- Crawlability fixes: sitemap, robots, canonicals, redirects.
- CI checks for SEO regressions.

## Key Rules

- Semantic HTML first: what helps the crawler helps the screen reader — the overlap is the discipline.
- Every indexable page has a unique title, description, and canonical; duplicates are defects.
- Structured data matches the visible content; schema the page does not demonstrate is spam with markup.
- SPA content renders for crawlers: SSR or pre-render for critical routes; invisible content does not rank.
- Canonicals resolve duplicates definitively; parameters and facets do not multiply the index.
- Sitemaps are generated, current, and referenced from robots.txt.
- Redirect chains are flattened to one hop; every extra hop leaks equity.
- SEO checks run in CI; regressions in titles, canonicals, or schema block merge.

## Examples

````html
<!-- Technical SEO: the complete head for an article page. -->

<head>
  <title>Data Contracts in Practice — SkillStack Engineering</title>
  <meta name="description"
        content="How producer-consumer schema agreements stop breaking
                  downstream pipelines, with CI-enforced examples.">
  <link rel="canonical" href="https://example.com/blog/data-contracts">
  <meta name="robots" content="index, follow, max-image-preview:large">

  <!-- Open Graph / social preview -->
  <meta property="og:type" content="article">
  <meta property="og:title" content="Data Contracts in Practice">
  <meta property="og:description" content="Schema agreements that stop breaking pipelines.">
  <meta property="og:image" content="https://example.com/og/data-contracts.png">
  <meta property="og:url" content="https://example.com/blog/data-contracts">
  <meta name="twitter:card" content="summary_large_image">

  <!-- Structured data: matches the visible content exactly -->
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    "headline": "Data Contracts in Practice",
    "datePublished": "2026-12-18",
    "dateModified": "2026-12-20",
    "author": { "@type": "Person", "name": "Engineering Team" },
    "publisher": { "@type": "Organization", "name": "Example" },
    "mainEntityOfPage": "https://example.com/blog/data-contracts"
  }
  </script>
</head>
<body>
  <!-- Semantic structure: one h1, ordered headings, real links -->
  <main>
    <article>
      <h1>Data Contracts in Practice</h1>
      <nav aria-label="Breadcrumb">
        <ol class="breadcrumb">
          <li><a href="/">Home</a></li>
          <li><a href="/blog">Blog</a></li>
          <li aria-current="page">Data Contracts in Practice</li>
        </ol>
      </nav>
      <!-- sections with h2/h3; internal links as real <a href> -->
    </article>
  </main>
</body>
````
