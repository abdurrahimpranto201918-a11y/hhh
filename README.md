# hhh

## ShopEase

Django-ভিত্তিক বাংলা গ্যাজেট শপের প্রাথমিক সংস্করণ। SQLite ডিফল্ট ডাটাবেস; পণ্য ও ক্যাটাগরি Django admin থেকে পরিচালনা করা যায়।

## Windows-এ চালানো

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

সাইট: `http://127.0.0.1:8000/`  
প্রোডাক্ট: `http://127.0.0.1:8000/products/`  
লগইন: `http://127.0.0.1:8000/auth/login/`  
অ্যাডমিন: `http://127.0.0.1:8000/admin/`

অ্যাডমিনে ক্যাটাগরি ও পণ্য যোগ করুন। প্রতিটি পণ্যের জন্য ছবি আপলোড করা যায়।

প্রোডাকশনে স্থায়ী Django secret key-এর জন্য `DJANGO_SECRET_KEY` environment variable সেট করুন। এটি source control-এ সংরক্ষণ করবেন না।
