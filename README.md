# Django + AWS S3 File Upload

A Django project that uploads files directly to AWS S3 instead of storing them on the server.

---

## What This Project Does

Users can upload files through a simple web form. The files get stored in an AWS S3 bucket and are accessible via a pre-signed URL.

---

## Setup Steps

### 1. AWS Setup

1. Create an [AWS Free Tier](https://aws.amazon.com/free/) account
2. Go to **IAM** → Create a new user → Attach `AmazonS3FullAccess` permission
3. Generate **Access Key** and **Secret Key** — save these
4. Go to **S3** → Create a new bucket (note the bucket name and region)

### 2. Clone the Repo

```bash
git clone https://github.com/YOUR_USERNAME/django-s3-cloudfiles.git
cd django-s3-cloudfiles
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example env file and fill in your AWS credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```
AWS_ACCESS_KEY_ID=your_access_key_here
AWS_SECRET_ACCESS_KEY=your_secret_key_here
AWS_STORAGE_BUCKET_NAME=your_bucket_name_here
AWS_S3_REGION_NAME=ap-south-1
```

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Start the Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` — upload a file and check your S3 bucket!

---

## Key Configuration (settings.py)

Django 4.2+ requires the new `STORAGES` dictionary format — the old `DEFAULT_FILE_STORAGE` is ignored:

```python
STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3boto3.S3Boto3Storage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}
```

> **Important:** Do NOT define `MEDIA_ROOT` when using S3. Defining it forces Django to use local file storage and silently overrides your S3 config.

---

## Tech Stack

- Python 3.x
- Django 6.0
- AWS S3 (via `django-storages` + `boto3`)
- SQLite (development database)

---

## Common Issues

| Problem | Fix |
|---|---|
| Files saving locally instead of S3 | Remove `MEDIA_ROOT` from settings.py |
| `DEFAULT_FILE_STORAGE` being ignored | Use `STORAGES` dict (Django 4.2+) |
| Missing packages error | Run `pip install boto3 django-storages` |
| Credentials not loading | Make sure `.env` file exists and `load_dotenv()` is called in settings.py |
