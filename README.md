# BOOKLOOP – Community Library & Book Exchange Hub

A Django application for students to list academic books for lending or swapping, browse a paginated catalog, create accounts, upload profile avatars and send book requests.

## Features
- Public showcase homepage and responsive design
- Book catalog with search, category filter and 5-item pagination
- Book create/read/update/delete using Django ORM
- Only the owner can edit or delete a listing
- Signup, login and logout
- Profile avatar upload/update (JPG/JPEG/PNG/WEBP, maximum 2 MB)
- ISBN, edition, copies, required title/author and request-message validation
- Borrow/swap inquiry form and duplicate request protection
- Django admin

## Run locally (Windows PowerShell)
Open this folder in VS Code and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate
python -m pip install -r requirements.txt
python manage.py makemigrations books accounts
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Suggested practical demo
1. Open the home page and explain the navigation and public showcase.
2. Sign up with a username, email, password and optional avatar.
3. Add a book with a valid ISBN, edition and copy count.
4. Open the catalog and demonstrate five-per-page pagination (add at least six books).
5. Open a book detail page.
6. Log in as another user and submit a borrow/swap request.
7. Log in as the listing owner and demonstrate edit/delete.
8. Try invalid ISBN, empty title/author, invalid copy/edition values and an oversized/wrong-format avatar.
9. Open `/admin/` and show the Book and BorrowRequest records.

## Git version control
Run these commands from the project root. Make commits at meaningful milestones rather than one final commit.

```powershell
git init
git add .
git commit -m "Create Django project and apps"
git add .
git commit -m "Build BOOKLOOP responsive public interface"
git add .
git commit -m "Add book models and validation forms"
git add .
git commit -m "Implement book CRUD and owner permissions"
git add .
git commit -m "Add authentication and profile avatars"
git add .
git commit -m "Add borrowing requests and pagination"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/bookloop.git
git push -u origin main
```

Create the empty `bookloop` repository on GitHub first and replace `YOUR-USERNAME`.

## PythonAnywhere deployment outline
1. Create a PythonAnywhere account and upload/clone this project into your home directory.
2. Create a virtualenv and install `requirements.txt`.
3. In the Web tab, create a manual Django configuration and point the WSGI file to this project's `book_exchange.wsgi` application.
4. Set environment variables `DEBUG=False`, `SECRET_KEY` (a new private random value), and `ALLOWED_HOSTS=yourusername.pythonanywhere.com`.
5. In `book_exchange/settings.py`, keep the SQLite database at the persistent project path. Do not store it in a temporary directory.
6. Run `python manage.py migrate` and `python manage.py collectstatic`.
7. Configure the static files mapping to the project's `staticfiles/` directory and media mapping to the project's `media/` directory in the Web tab.
8. Reload the web app and test signup, image upload, book creation, pagination and requests on the live URL.

**Important:** Hosting requires your own PythonAnywhere account and deployment configuration. Do not publish your SECRET_KEY or upload your local database containing personal data to a public repository.

## Production settings
The settings module reads `DEBUG`, `SECRET_KEY` and `ALLOWED_HOSTS` from environment variables. Set them on the host; keep `DEBUG=False`. SQLite and local media are suitable for a small practical demonstration when stored persistently, but confirm your hosting plan's storage and backup limits.
