from flask import Flask , render_template , request ,redirect, url_for
import sqlite3

app = Flask(__name__)



@app.route('/')
def home():
    return render_template('add.html')

@app.route('/add',methods=['GET','POST'])
def addstud():
    if request.method == 'POST':
        name = request.form['name']
        regno=request.form['regno']
        course=request.form['course']
        contact=request.form['contact']
        
        conn= sqlite3.connect("student.db")
        conn.execute("INSERT INTO students (name,regno,course,contact) VALUES (?,?,?,?)",(name,regno,course,contact))

        conn.commit()
        conn.close()

        return redirect(url_for("addstud"))
    return render_template('add.html')

@app.route('/weave')
def weavestud():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("SELECT name,regno,course,contact FROM  students")
    students = cursor.fetchall()

    conn.close()

    return render_template('weave.html', students=students)

if __name__ == '__main__':
    app.run(debug=True)