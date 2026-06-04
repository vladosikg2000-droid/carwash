from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'secret_12345'

@app.route('/')
def index():
    return redirect(url_for('auth'))

@app.route('/auth', methods=['GET', 'POST'])
def auth():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if username == 'admin' and password == 'admin123':
            session['user'] = username
            return '<h1>Успешный вход! <a href="/">На главную</a></h1>'
        else:
            return '<h1>Ошибка! <a href="/auth">Попробуйте снова</a></h1>'
    
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Автомойка - Вход</title>
        <style>
            body { font-family: Arial; text-align: center; margin-top: 100px; }
            input { padding: 8px; margin: 5px; }
            button { padding: 8px 20px; }
        </style>
    </head>
    <body>
        <h1>🚗 Автомойка</h1>
        <h2>Вход в систему</h2>
        <form method="POST">
            <input type="text" name="username" placeholder="Логин" required><br>
            <input type="password" name="password" placeholder="Пароль" required><br>
            <button type="submit">Войти</button>
        </form>
        <p>Логин: admin | Пароль: admin123</p>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True, port=5000)