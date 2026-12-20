# Zezhen Wu Personal Website

Personal website for Zezhen Wu, Ph.D., live at [zezhenwu.com](https://zezhenwu.com/).

## Deployment

Every push to `main` deploys the site to GitHub Pages through `.github/workflows/deploy.yml`. The custom domain is set in the repo's Pages settings.

## Local preview

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Structure

```
├── index.html          # Home page
├── about.html          # About page
├── 404.html            # Not-found page
├── robots.txt
├── sitemap.xml
└── assets/
    ├── css/bjork-style.css
    ├── fonts/          # Albert Sans variable fonts
    └── img/            # Profile photo, favicon
```

## License

MIT. See LICENSE.
