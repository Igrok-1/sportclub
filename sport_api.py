from flask import Flask, request, jsonify, render_template
from flask_cors import CORS  # Важная строка для работы с браузером
import pymysql
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Разрешаем запросы из браузера

# Настройки базы данных
db_config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': '',
    'database': 'sport_club',
    'charset': 'utf8mb4'
}

# Список видов спорта
SPORTS_LIST = [
    "бокс",
    "кикбоксинг",
    "муай-тай",
    "BJJ",
    "вольная борьба",
    "тхэквондо",
    "ОФП"
]


# 📊 АДМИНКА - страница просмотра всех заявок
@app.route('/admin/applications')
def admin_applications():
    try:
        connection = pymysql.connect(**db_config)

        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            # Получаем все заявки, отсортированные по дате (новые сверху)
            sql = """
            SELECT id, name, phone, sport_type, 
                   DATE_FORMAT(created_at, '%d.%m.%Y %H:%i') as created_date
            FROM applications 
            ORDER BY created_at DESC
            """
            cursor.execute(sql)
            applications = cursor.fetchall()

        connection.close()

        # Передаем заявки в HTML шаблон
        return render_template('admin.html', applications=applications)

    except Exception as e:
        return f"Ошибка при загрузке заявок: {str(e)}"


# 🌐 API для получения видов спорта
@app.route('/api/sports', methods=['GET'])
def get_sports():
    return jsonify(SPORTS_LIST)


# 📝 API для принятия заявок
@app.route('/api/application', methods=['POST'])
def create_application():
    try:
        data = request.get_json()

        # Проверяем обязательные поля
        if not data or 'name' not in data or 'phone' not in data or 'sport_type' not in data:
            return jsonify({'error': 'Все поля обязательны: name, phone, sport_type'}), 400

        name = data['name']
        phone = data['phone']
        sport_type = data['sport_type']

        # Проверяем, что вид спорта есть в списке
        if sport_type not in SPORTS_LIST:
            return jsonify({'error': 'Неверный вид спорта'}), 400

        # Подключаемся к базе данных
        connection = pymysql.connect(**db_config)

        try:
            with connection.cursor() as cursor:
                # SQL запрос для добавления заявки
                sql = "INSERT INTO applications (name, phone, sport_type) VALUES (%s, %s, %s)"
                cursor.execute(sql, (name, phone, sport_type))
                application_id = cursor.lastrowid

            connection.commit()

            return jsonify({
                'success': True,
                'message': 'Заявка успешно добавлена',
                'applicationId': application_id
            })

        finally:
            connection.close()

    except Exception as e:
        return jsonify({'error': f'Ошибка сервера: {str(e)}'}), 500


# 📋 API для получения всех заявок (для админки)
@app.route('/api/admin/applications', methods=['GET'])
def api_admin_applications():
    try:
        connection = pymysql.connect(**db_config)

        with connection.cursor(pymysql.cursors.DictCursor) as cursor:
            sql = "SELECT * FROM applications ORDER BY created_at DESC"
            cursor.execute(sql)
            results = cursor.fetchall()

        connection.close()
        return jsonify(results)

    except Exception as e:
        return jsonify({'error': str(e)}), 500


# 🏠 Главная страница (опционально)
@app.route('/')
def home():
    return """
    <h1>Спортивный клуб API</h1>
    <p>Доступные endpoints:</p>
    <ul>
        <li><a href="/api/sports">GET /api/sports</a> - список видов спорта</li>
        <li>POST /api/application - принять заявку</li>
        <li><a href="/admin/applications">/admin/applications</a> - админка</li>
        <li><a href="/api/admin/applications">GET /api/admin/applications</a> - все заявки (JSON)</li>
    </ul>
    """


# 🚀 Запуск сервера
if __name__ == '__main__':
    print("🚀 Сервер запускается...")
    print("📊 Доступные URLs:")
    print("   🌐 Главная: http://127.0.0.1:3000/")
    print("   🥊 Виды спорта: http://127.0.0.1:3000/api/sports")
    print("   📊 Админка: http://127.0.0.1:3000/admin/applications")
    print("   📝 Тестовая форма: открой form.html в браузере")
    app.run(host='127.0.0.1', port=3000, debug=True)