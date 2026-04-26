from flask import Flask, request, session, redirect, url_for, jsonify
from flask_cors import CORS
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
# هاد السطر هو اللي كيسمح لـ Javascript يتواصل مع بايثون بلا مشاكل
CORS(app, supports_credentials=True)

app.secret_key = 'assri_association_2026_key'

# الاتصال بقاعدة البيانات
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_website"
)
cursor = db.cursor(dictionary=True)

@app.route('/signup', methods=['POST'])
def signup():
    full_name = request.form.get('full_name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    password = request.form.get('password')
    
    hashed_password = generate_password_hash(password)
    
    try:
        sql = "INSERT INTO users (full_name, email, phone, password) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (full_name, email, phone, hashed_password))
        db.commit()
        return '<h2 style="color:green; text-align:center;">تم إنشاء الحساب بنجاح! <a href="http://127.0.0.1:5500/login.html">سجل الدخول من هنا</a></h2>'
    except:
        return '<h2 style="color:red; text-align:center;">هذا الإيميل مسجل مسبقاً!</h2>'

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')

    sql = "SELECT * FROM users WHERE email = %s"
    cursor.execute(sql, (email,))
    user = cursor.fetchone()

    if user and check_password_hash(user['password'], password):
        session['user_id'] = user['id']
        session['user_name'] = user['full_name']
        return redirect('http://127.0.0.1:5500/index.html')
    else:
        return '<h2 style="color:red; text-align:center;">الإيميل أو كلمة المرور خاطئة!</h2>'

@app.route('/get_user')
def get_user():
    if 'user_name' in session:
        return jsonify({'logged_in': True, 'user_name': session['user_name']})
    return jsonify({'logged_in': False})

@app.route('/logout')
def logout():
    session.clear()
    return redirect('http://127.0.0.1:5500/index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)