from flask import Flask, render_template, request, redirect, url_for
import pymysql

app = Flask(__name__)

# Database configuration - Update these with your MySQL credentials
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'  # Change this to your MySQL password
app.config['MYSQL_DB'] = 'bus_reservation'

def get_db_connection():
    return pymysql.connect(host=app.config['MYSQL_HOST'],
                           user=app.config['MYSQL_USER'],
                           password=app.config['MYSQL_PASSWORD'],
                           db=app.config['MYSQL_DB'])

def create_table():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reservations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) NOT NULL,
            phone VARCHAR(20) NOT NULL,
            departure VARCHAR(100) NOT NULL,
            destination VARCHAR(100) NOT NULL,
            date DATE NOT NULL,
            time TIME NOT NULL,
            seats INT NOT NULL
        )
    ''')
    connection.commit()
    cursor.close()
    connection.close()

create_table()  # Create table on startup

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/reserve', methods=['POST'])
def reserve():
    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']
    departure = request.form['departure']
    destination = request.form['destination']
    date = request.form['date']
    time = request.form['time']
    seats = request.form['seats']

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO reservations (name, email, phone, departure, destination, date, time, seats) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                   (name, email, phone, departure, destination, date, time, seats))
    connection.commit()
    cursor.close()
    connection.close()

    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)