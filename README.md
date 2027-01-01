# Campus Lost & Found

Responsive campus lost-and-found application built with HTML, CSS, JavaScript and Supabase (Postgres + Storage).

## Features

- Shared Supabase database for lost/found reports, filters and details
- Supabase Storage uploads for item images
- Admin sign-in and protected report update/delete actions
- Responsive pages for mobile, tablet and desktop

## Project report

`Campus-Lost-and-Found-Project-Report.pdf` contains the assignment report draft. Replace the student-information blanks and update the deployment/testing sections after GitHub Pages and Supabase have been verified. Regenerate it with `python3 create_project_report.py`.

## Set up Supabase

1. Open the Supabase project and go to **SQL Editor**.
2. Run all SQL in `supabase-schema.sql`. It creates the tables, indexes, Storage bucket, demo rows and Row Level Security policies.
3. In **Authentication > Users**, create an admin user and confirm its email if required.
4. Copy that user's UUID and run `insert into public.admin_users (user_id) values ('AUTH_USER_UUID');` in SQL Editor.
5. `supabase-config.js` contains the project's URL and **publishable** key. Publishable keys are intended for browser use; never put a `service_role` or secret key in this file.

The website can publicly read reports and submit reports. Only signed-in user IDs in `admin_users` can update or delete records. Use realistic test contacts when running the demo because public reports are visible to visitors.

## Run locally

```bash
git clone https://github.com/careenoh/lost-found-campus.git
cd lost-found-campus
python3 -m http.server 8080
```

Open `http://localhost:8080`. The static pages require internet access to use Supabase. Other than the Supabase project, no package or paid service is required.

## Test

1. Run the SQL setup and confirm demo records appear on the homepage.
2. Search by an item name or location; test category and status filters.
3. Submit a lost report and a found report; check that each is saved after reload.
4. Upload a small JPG/PNG/WebP/GIF image (maximum 4 MB) and verify item details.
5. Sign in at `admin.html` with the authorized user, mark an item recovered, delete a test report, and verify changes after reload.
6. Submit an invalid form and verify browser validation prevents saving.

## Publish

Push the files to GitHub and enable **Settings > Pages > Build and deployment > GitHub Actions**. The workflow at `.github/workflows/pages.yml` publishes the static site. Configure the Supabase project's allowed redirect URLs for the final public domain if you change the auth flow.
