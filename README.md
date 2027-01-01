# Campus Lost & Found

Tovuti ya Lost & Found Management System kwa wanafunzi na wafanyakazi wa chuo.

## Features

- Homepage na utafutaji wa haraka
- Kuripoti lost items na found items
- Utafutaji kwa jina, eneo, aina na status
- Ukurasa wa maelezo ya kila kitu
- Admin dashboard ya kusimamia ripoti
- Kuongeza, kufuta na kuweka kitunachorudishwa kuwa recovered
- LocalStorage kwa data
- Responsive kwa desktop, tablet na mobile

## Run locally

1. Download or clone the repository.
2. Open `index.html` in a modern browser.

Alternatively, run a local server:

```bash
cd lost-found-campus
python3 -m http.server 8080
```

Open `http://localhost:8080`.

No internet connection or external package is required after the files are downloaded.

## Testing

1. Open the homepage and confirm sample statistics and cards.
2. Search for "laptop", "library", or "Samsung".
3. Open Lost or Found page and submit a valid report.
4. Upload a small image and confirm it appears on item details.
5. Open item details and confirm name, date, location, description and contact.
6. Open `admin.html`, mark an item recovered, delete a report, and refresh.
7. Test mobile and desktop layouts.

## Publish online

The project is suitable for GitHub Pages or any static hosting platform.

For GitHub Pages:

1. Push changes to the `main` branch.
2. Open repository Settings > Pages.
3. Select `Deploy from a branch`.
4. Select `main` and `/ (root)`.
5. Open the generated public URL.
