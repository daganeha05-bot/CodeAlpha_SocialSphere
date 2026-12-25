# SocialSphere

A beginner-friendly social media platform built with **Django, MySQL, HTML, CSS and JavaScript**.

## Included features

- User registration, login and logout
- Home feed with posts from users
- Create text posts and optional image posts
- User profile pages with bio and profile picture
- Edit your own profile
- Like and unlike posts
- Add and delete your own comments
- Follow and unfollow users
- Follower and following lists
- Responsive dark modern interface

## 1. Requirements

- Python 3.10 or newer
- MySQL Server
- VS Code (recommended)

## 2. Create the MySQL database

Open MySQL Workbench or the MySQL command line and run:

```sql
CREATE DATABASE socialsphere_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Do not create tables manually. Django creates them with migrations.

## 3. Configure the project

1. Extract the ZIP.
2. Open the extracted `SocialSphere` folder in VS Code.
3. Open Terminal > New Terminal.
4. Create and activate a virtual environment:

**Windows PowerShell**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:
```cmd
venv\Scripts\activate.bat
```

5. Install packages:
```bash
pip install -r requirements.txt
```

6. Copy `.env.example` to a new file named `.env`.
7. Open `.env` and enter your actual MySQL password. Keep `.env` private; it is excluded from Git.

## 4. Run database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## 5. Start the website

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## 6. Optional admin account

```bash
python manage.py createsuperuser
```

Admin panel: http://127.0.0.1:8000/admin/

## Troubleshooting

- **Access denied for MySQL user:** Check `DB_USER` and `DB_PASSWORD` in `.env`.
- **Unknown database:** Run the `CREATE DATABASE socialsphere_db ...` SQL command.
- **Can't connect to MySQL:** Make sure MySQL Server is installed and running, and check `DB_HOST` and `DB_PORT`.
- **Pillow error:** Run `pip install --upgrade Pillow`.

## Notes

- The app uses Django's built-in authentication and password hashing.
- The first user to register is not automatically an admin.
- Uploaded images are stored in the local `media/` directory during development.
- `DEBUG=True` is for local development only. Do not deploy this configuration publicly.
