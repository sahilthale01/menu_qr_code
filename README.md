# 🍽️ Django QR Code Generator

A simple Django project to generate downloadable QR codes for restaurant menus. Built with Django, Pillow, Bootstrap, and the `qrcode` Python library.

---

## 🚀 Features

- Form to input restaurant name and menu URL
- QR code generation using `qrcode`
- Image saved to `media/` and downloadable via link
- Responsive UI with Bootstrap 5

---

## 🛠️ Tech Stack

- Python 3.x
- Django
- Pillow
- Bootstrap 5
- qrcode (Python library)

---

## 📦 Setup Instructions

1. **Clone the repo** 
   ```bash :
   git clone https://github.com/your-username/django-qr-code-generator.git
   cd django-qr-code-generator

2.  **Create virtual environment** 
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3.  **Install dependencies** 
pip install -r requirements.txt

4.  **Run the server** 
python manage.py runserver

5. **Visit**
http://127.0.0.1:8000/

---

## 📁 Folder Structure

django_qr_code_project/
├── manage.py
├── db.sqlite3
├── media/
│   └── <generated QR images>
├── templates/
│   ├── generate_qr_code.html
│   └── download_qr.html
├── requirements.txt
├── .gitignore
├── README.md
└── django_qr_code_project/
    ├── settings.py
    ├── urls.py
    ├── views.py
    ├── forms.py

---

## 📄 License

- MIT License