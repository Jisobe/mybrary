<p align="center">
  <img src="mybrary_frontend/src/img/Mybrary.png" alt="Mybrary logo: an open book forming the letter M, with the tagline Catalog your home library" width="460">
</p>

# Mybrary: A Home Library Catalog

**A full-stack React + Django app for cataloging the books you own, finding new ones through the Open Library and NYT Best Sellers APIs, and talking about them in a community board.**

![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![Redux Toolkit](https://img.shields.io/badge/Redux%20Toolkit-state-764ABC?logo=redux&logoColor=white)
![React Bootstrap](https://img.shields.io/badge/React%20Bootstrap-UI-7952B3?logo=bootstrap&logoColor=white)
![Django](https://img.shields.io/badge/Django-4.0-092E20?logo=django&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/DRF-REST%20API-A30000?logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-database-4169E1?logo=postgresql&logoColor=white)
![Status: archived](https://img.shields.io/badge/status-archived%20student%20work-lightgrey)

> [!NOTE]
> Archived student work, May 2022. A solo project I built during the Code Platoon full-stack bootcamp. This repo is no longer maintained. I'm keeping it as it was, rough edges included, to show where I started. The only changes since are a few fixes in December 2026 so it runs and keeps keys out of the code, plus a fallback carousel on the home page (see [Looking Back](#looking-back)).

<p align="center">
  <img src="screenshots/home.png" alt="Mybrary home page with the welcome message and a Popular Picks carousel showing the cover of Project Hail Mary" width="900">
</p>

## Table of Contents

- [At a Glance](#at-a-glance)
- [Features](#features)
- [Screenshots](#screenshots)
- [How It Fits Together](#how-it-fits-together)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Backend Setup](#backend-setup)
  - [Frontend Setup](#frontend-setup)
  - [Using the App](#using-the-app)
  - [Troubleshooting](#troubleshooting)
- [Looking Back](#looking-back)

## At a Glance

| | |
| --- | --- |
| **What it is** | A personal library catalog with a community board, built in about two weeks as my solo bootcamp project |
| **Frontend** | React 18 with React Router, Redux Toolkit, React Bootstrap and Axios |
| **Backend** | Django 4 + Django REST Framework, with session login and a viewset per model |
| **Database** | PostgreSQL, 8 models: users, libraries, wish lists, books, posts, comments, social groups and friend requests |
| **Outside data** | [Open Library](https://openlibrary.org/developers/api) search and covers for adding books, and the [NYT Books API](https://developer.nytimes.com/docs/books-product/1/overview) for current best sellers, with Open Library covers as a fallback |

## Features

- **Your library:** create a library, then add books by searching Open Library (with cover images) or by typing them in. Each book stores its author, description, a 0–5 rating, where it's shelved, how many copies you have and whether it's loaned out.
- **Book details:** open any book to see, edit or delete it.
- **Best sellers:** the home page shows a carousel of the current New York Times best sellers. If the NYT list can't load (for example, without an API key), it shows a "Popular Picks" carousel of covers from Open Library instead. I added that fallback in December 2026.
- **Community board:** write posts about books, comment on other people's posts, and see your own posts in one place.
- **Accounts:** sign up, log in and log out. Every page except the home and signup pages requires login.
- **Started but not finished:** groups, friends, a reading queue and a wish list. The models and API endpoints exist, but their pages are placeholders.

## Screenshots

The data in these screenshots comes from the `seed_demo` command (see [Using the App](#using-the-app)).

**Your library.** Every book you own, with a search box to filter by title.

<img src="screenshots/library.png" alt="Reader's Library page: a search box, an Add Book button and a Master Book List of twelve titles shown as buttons" width="900">

**Adding a book.** Search Open Library from the Add Book popover, then pick a cover from the results.

| Search | Results |
| --- | --- |
| <img src="screenshots/add-book-search.png" alt="Add Book popover with Search and Manual tabs and a search for the unwanted" width="480"> | <img src="screenshots/open-library-results.png" alt="Top Search Results modal showing a grid of book covers from Open Library" width="340"> |

**Community board.** Recent posts from every reader, with the books and comments attached.

<img src="screenshots/community.png" alt="Community page with five recent post cards, each with Book and Comment dropdowns and Edit and Comment buttons" width="900">

| My posts | Writing a post |
| --- | --- |
| <img src="screenshots/my-posts.png" alt="My posts page with three post cards showing the linked book and a comment" width="560"> | <img src="screenshots/add-post.png" alt="Add Post popover with title, description and a book picker listing books from the library" width="260"> |

<details>
<summary>More screenshots: dashboard, login and book details</summary>

**Dashboard** after logging in, linking to the library, community, reading queue and wish list (the last two were never built).

<img src="screenshots/dashboard.png" alt="Logged-in dashboard with four book-shaped links: Library, Community, Reading Queue and Wish List" width="900">

**Login** popover on the home page.

<img src="screenshots/login.png" alt="Home page with the login popover open, showing username and password fields and sign up and reset password links" width="900">

**Book details**, showing a book's title, author, rating, description and shelf location, with buttons to delete or update it.

<img src="screenshots/book-detail.png" alt="Book detail table for The Martian by Andy Weir, rated 5, shelved in the office, with Delete and Update buttons" width="900">

</details>

## How It Fits Together

```mermaid
flowchart LR
    Browser["React app<br/>localhost:3000"] -->|REST + session cookie| API["Django REST API<br/>localhost:8000/mybrary_api/"]
    API --> DB[(PostgreSQL<br/>mybrary_db)]
    Browser -->|book search and covers| OL[Open Library API]
    Browser -->|best-seller lists| NYT[NYT Books API]
    Browser -.->|fallback covers| OL
```

## Getting Started

### Prerequisites

- **Python 3.9 or 3.10.** The 2022 package versions in `requirements.txt` (for example Pillow 9.1 and cryptography 36) may not install on newer Python versions.
- **PostgreSQL**, running locally.
- **Node.js and npm.**
- *(Optional)* A free [NYT Books API key](https://developer.nytimes.com/get-started), for the best-seller lists.

### Backend Setup

1. Clone the repo and move into it:

    ```bash
    git clone https://github.com/Jisobe/mybrary.git
    cd mybrary
    ```

2. Create and activate a virtual environment, then install the requirements:

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

3. Generate a Django secret key:

    ```bash
    python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
    ```

    Create a `.env` file in the project root (next to `manage.py`) and paste the key in:

    ```bash
    SECRET_KEY="paste-your-secret-key-here"
    ```

    `settings.py` reads this file on startup. `.env` is in `.gitignore`, so the key is never committed.

4. Create the database. The name must be `mybrary_db` to match `settings.py`:

    ```bash
    createdb mybrary_db
    ```

    If you see `Is the server running locally and accepting connections on that socket?`, start PostgreSQL first: `brew services start postgresql` on macOS, or `sudo service postgresql start` on Linux.

5. Create the tables. The migrations are already in the repo, so you only need to apply them:

    ```bash
    python manage.py migrate
    ```

6. Start the backend server from the project root:

    ```bash
    python manage.py runserver
    ```

    The API is now at `http://localhost:8000/mybrary_api/`.

[Back to top](#mybrary-a-home-library-catalog)

### Frontend Setup

1. In a second terminal, move into the frontend folder and install packages:

    ```bash
    cd mybrary_frontend
    npm install
    ```

2. *(Optional)* Create `mybrary_frontend/.env` with your NYT Books API key. Without it, everything still works, and the home page shows Open Library "Popular Picks" instead of the best-seller lists:

    ```bash
    REACT_APP_NYT_API_KEY=your-nyt-api-key
    ```

3. Start the frontend:

    ```bash
    npm start
    ```

    The app opens at `http://localhost:3000`. If you change `.env`, stop and restart `npm start` so React picks up the change.

[Back to top](#mybrary-a-home-library-catalog)

### Using the App

1. Open `http://localhost:3000` and choose **Sign up**. A new database has no users, so you need to create an account before you can log in.
2. Log in, open **Library** and give your library a name.
3. Add books by searching Open Library, or enter them by hand.
4. Visit **Community** to write a post or comment on one.

> [!TIP]
> To try it with sample data, sign up through the app, then run `python manage.py seed_demo --username <your username>`. It adds 12 books to your library, three other readers with their own posts, comments, groups and friend requests. Run it again any time; it won't make duplicates, and `--reset` starts the demo data over.

### Troubleshooting

| Problem | Fix |
| --- | --- |
| `localhost:8000` shows `TemplateDoesNotExist: index.html` | That's expected in development. Django only serves the React app after a production build (`npm run build` in `mybrary_frontend`). Use `localhost:3000` instead. |
| Blank white page at `localhost:3000` | Open the browser console (right-click → Inspect → Console) for the error, and restart `npm start` after any `.env` change. |
| Login doesn't work | Sign up first. A fresh `mybrary_db` has no users. |
| `ImproperlyConfigured: SECRET_KEY is missing` | Create the root `.env` file from [step 3](#backend-setup). |
| `pip install` fails building `psycopg2` | `requirements.txt` lists both `psycopg2` and `psycopg2-binary`. Install PostgreSQL's development files (`brew install postgresql` provides `pg_config`), or remove the `psycopg2==2.9.3` line and keep `psycopg2-binary`. |
| Home page shows "Popular Picks" instead of best sellers | The NYT list didn't load. Add `REACT_APP_NYT_API_KEY` to `mybrary_frontend/.env` and restart `npm start`. If you already have, check the browser console: a 401 means NYT no longer accepts the key. |

[Back to top](#mybrary-a-home-library-catalog)

## Looking Back

This was my first full-stack app built entirely on my own, and it shows. What I'd do differently now:

- **Keep secrets out of code from day one.** The Django secret key and my NYT API key were both committed. In December 2026 I moved them into `.env` files, which are ignored by git.
- **Watch for silent typos.** Every viewset spells `perform_create` as `perfrom_create`. DRF never calls the misspelled hook, so new records don't get their owner set automatically. Nothing errors, it just quietly doesn't run.
- **Check what each user can see.** The library endpoint returns every user's libraries, not just your own. The page filters them, but the API doesn't.
- **Test the small things.** Signup sent `email.charAt` (a function) instead of the email, so emails were never saved. The friends endpoint filtered on a field that doesn't exist and crashed. And if the best-seller request failed, the home page threw an error that blanked the whole app. I fixed all three in December 2026, and a couple of basic tests would have caught them in 2022.
- **Plan for outside services going away.** By 2026 I couldn't get into my NYT developer account, so the home carousel had nothing to show. I added an Open Library fallback so the page still works without a key.
- **Finish fewer features well.** Groups, friends, a reading queue and a wish list were all started. Fewer, finished features would have made a stronger demo.
- **Don't hard-code URLs.** The API's base URL is fixed to `localhost:8000`, so the frontend can't be deployed without editing code.

[Back to top](#mybrary-a-home-library-catalog)
