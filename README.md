# E-Commerce Products API (Django REST Framework)

A REST API for an online store that lists **products** and **categories**.
It comes with **25 sample products in 5 categories**, which load automatically when you run `migrate`.

- **Framework:** Django 5 + Django REST Framework
- **Database:** SQLite (no setup needed)
- **Features:** full CRUD, search, category and price filters, sorting, pagination, and a browsable API you can open in your browser

---

## Project structure

```
ecommerce_api/
├── manage.py
├── requirements.txt
├── ecommerce/                 # project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── products/                  # the app
    ├── models.py              # Category and Product tables
    ├── serializers.py         # model <-> JSON conversion and validation
    ├── views.py               # API logic and filters
    ├── urls.py                # API routes
    ├── admin.py               # Django admin setup
    ├── tests.py               # automated API tests
    └── migrations/
        ├── 0001_initial.py        # creates the tables
        └── 0002_seed_products.py  # inserts the 25 products
```

---

## API endpoints

| Method | URL | What it does |
|---|---|---|
| GET | `/api/` | API root, with links to all endpoints |
| GET | `/api/products/` | List products (10 per page) |
| GET | `/api/products/{id}/` | View one product |
| POST | `/api/products/` | Create a product *(login required)* |
| PUT / PATCH | `/api/products/{id}/` | Update a product *(login required)* |
| DELETE | `/api/products/{id}/` | Delete a product *(login required)* |
| GET | `/api/categories/` | List categories, with product counts |
| GET | `/api/categories/{id}/products/` | Products in one category |
| — | `/admin/` | Django admin panel |

**Query parameters for `/api/products/`** (you can combine them):

| Example | Meaning |
|---|---|
| `?search=python` | Search name, description and brand |
| `?category=books` | Filter by category slug (or id) |
| `?min_price=1000&max_price=3000` | Price range |
| `?available=true` | Only in-stock items |
| `?ordering=price` / `?ordering=-rating` | Sort (`-` means descending) |
| `?page=2` | Next page of results |

Category slugs: `electronics`, `clothing`, `home-kitchen`, `books`, `sports-outdoors`.

---

# PART 1: Run and test the API on your computer

### Step 1. Install Python
Install Python 3.10 or newer from https://www.python.org/downloads/.
On Windows, tick **"Add Python to PATH"** during setup. Check it works:

```bash
python --version
```
(On macOS or Linux you may need `python3` instead of `python` in every command below.)

### Step 2. Open the project folder in a terminal
Unzip `ecommerce_api.zip`, then:

```bash
cd ecommerce_api
```

### Step 3. Create and activate a virtual environment

```bash
python -m venv venv
```

Activate it:

- **Windows (Command Prompt):** `venv\Scripts\activate`
- **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
- **macOS / Linux:** `source venv/bin/activate`

You should see `(venv)` at the start of your prompt.

### Step 4. Install the dependencies

```bash
pip install -r requirements.txt
```

### Step 5. Create the database and load the 25 products

```bash
python manage.py migrate
```

This creates `db.sqlite3`, builds the tables, and inserts the sample data.

### Step 6. Create an admin account
You need this to add, edit or delete products.

```bash
python manage.py createsuperuser
```
Enter a username, email (optional) and password.

### Step 7. (Optional) Run the automated tests

```bash
python manage.py test
```
You should see `OK` at the end.

### Step 8. Start the server

```bash
python manage.py runserver
```

### Step 9. Test the API in your browser
Open these links. DRF shows a page you can click through, called the browsable API:

1. http://127.0.0.1:8000/api/ — the API root
2. http://127.0.0.1:8000/api/products/ — the first 10 of 25 products. Use the **Next** link to page through.
3. http://127.0.0.1:8000/api/products/1/ — a single product
4. http://127.0.0.1:8000/api/products/?category=electronics — electronics only
5. http://127.0.0.1:8000/api/products/?search=python — search
6. http://127.0.0.1:8000/api/products/?ordering=-price — most expensive first
7. http://127.0.0.1:8000/api/products/?min_price=500&max_price=1500 — price range
8. http://127.0.0.1:8000/api/categories/ — categories with product counts
9. http://127.0.0.1:8000/api/products/?format=json — raw JSON

**Test creating a product:**
1. Click **Log in** at the top right and sign in with your superuser account.
2. Go to http://127.0.0.1:8000/api/products/ and scroll to the form at the bottom.
3. Fill in a name, price, stock and category, then click **POST**. You should get `201 Created`.
4. Open the new product's URL (for example `/api/products/26/`). Edit it with **PUT**, or remove it with **DELETE**.

You can also manage products at http://127.0.0.1:8000/admin/.

Press `Ctrl + C` in the terminal to stop the server.

---

# PART 2: Deploy to PythonAnywhere

In the steps below, replace **`yourusername`** with your PythonAnywhere username.

### Step 1. Create an account
Sign up for a free **Beginner** account at https://www.pythonanywhere.com.
Your site will be at `https://yourusername.pythonanywhere.com`.

### Step 2. Upload the project
Use **either** option.

**Option A: upload the ZIP (simplest)**
1. Open the **Files** tab.
2. Make sure you are in `/home/yourusername/`, then click **Upload a file** and choose `ecommerce_api.zip`.
3. Open the **Consoles** tab and start a **Bash** console.
4. Unzip it:
   ```bash
   unzip ecommerce_api.zip
   ls ecommerce_api        # you should see manage.py
   ```

**Option B: from GitHub**
Push the project to a GitHub repository first. Then, in a Bash console:
```bash
git clone https://github.com/<your-github-name>/ecommerce_api.git
```

### Step 3. Create a virtual environment and install packages
In the Bash console:

```bash
mkvirtualenv --python=/usr/bin/python3.12 ecommerce-venv
cd ~/ecommerce_api
pip install -r requirements.txt
```
The prompt now starts with `(ecommerce-venv)`.
If you open a new console later, run `workon ecommerce-venv` to activate it again.

### Step 4. Set up the database, static files and admin user

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

- `migrate` creates the database on the server and loads the 25 products.
- `collectstatic` gathers the CSS and JS used by the browsable API and admin into the `staticfiles/` folder.

### Step 5. Create the web app
1. Open the **Web** tab and click **Add a new web app**, then **Next**.
2. Choose **Manual configuration**. Do *not* choose the "Django" option, because it would create a new, empty project.
3. Choose **Python 3.12**, the same version you used in Step 3. Click **Next**.

### Step 6. Configure the Web tab
On the Web tab page, fill in:

| Setting | Value |
|---|---|
| **Source code** | `/home/yourusername/ecommerce_api` |
| **Working directory** | `/home/yourusername/ecommerce_api` |
| **Virtualenv** | `/home/yourusername/.virtualenvs/ecommerce-venv` |

### Step 7. Edit the WSGI configuration file
In the **Code** section, click the link for the **WSGI configuration file**
(`/var/www/yourusername_pythonanywhere_com_wsgi.py`).
**Delete everything in it** and replace it with:

```python
import os
import sys

# Path to your project folder (the one that contains manage.py)
path = "/home/yourusername/ecommerce_api"
if path not in sys.path:
    sys.path.insert(0, path)

os.environ["DJANGO_SETTINGS_MODULE"] = "ecommerce.settings"

# Production settings
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_SECRET_KEY"] = "paste-a-long-random-secret-key-here"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

To generate a secret key, run this in your Bash console and paste the output into the file:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
Click **Save**.

### Step 8. Map the static files
Back on the **Web** tab, under **Static files**, add:

| URL | Directory |
|---|---|
| `/static/` | `/home/yourusername/ecommerce_api/staticfiles` |

Without this, the browsable API and admin pages will show without any styling.

### Step 9. Reload and test
1. Click the green **Reload yourusername.pythonanywhere.com** button at the top of the Web tab.
2. Open these in your browser:
   - `https://yourusername.pythonanywhere.com/api/`
   - `https://yourusername.pythonanywhere.com/api/products/`
   - `https://yourusername.pythonanywhere.com/api/products/?category=books`
   - `https://yourusername.pythonanywhere.com/api/categories/`
   - `https://yourusername.pythonanywhere.com/admin/`
3. Log in through **Log in** (top right) and try a POST, as you did in Part 1, Step 9.

Your API is live. 🎉

---

## Updating the site later
After changing code (re-uploading files or running `git pull`), run these in a Bash console:

```bash
workon ecommerce-venv
cd ~/ecommerce_api
python manage.py migrate              # only if models changed
python manage.py collectstatic --noinput
```
Then click **Reload** on the Web tab. **Code changes don't appear until you reload.**

---

## Troubleshooting

| Problem | Fix |
|---|---|
| "Something went wrong :-(" page | Web tab → **Error log**. The last lines show the real Python error. |
| `ModuleNotFoundError: No module named 'django'` | The Virtualenv path in the Web tab is wrong, or `pip install` was run outside the venv. Run `workon ecommerce-venv`, then `pip install -r requirements.txt`. |
| `No module named 'ecommerce'` | The `path` in the WSGI file must be the folder that **contains `manage.py`**. Check it with `ls ~/ecommerce_api`. |
| `DisallowedHost` / Bad Request (400) | `.pythonanywhere.com` is already in `ALLOWED_HOSTS`. If you use a custom domain, add it in `settings.py`. |
| Pages look plain, with no CSS | Run `collectstatic`, check the `/static/` mapping in Step 8, then Reload. |
| `no such table: products_product` | You skipped `python manage.py migrate` on the server. |
| Product list is empty | Run `python manage.py migrate` again. It's safe, and the seed data won't be duplicated. |
| Python version mismatch error | The web app's Python version (Step 5) must match the venv's version (Step 3). |

> **Free account note:** free web apps are switched off after 3 months unless you log in and click
> **"Run until 3 months from today"** on the Web tab. PythonAnywhere sends a reminder email first.
