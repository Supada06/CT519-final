from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Sample data for references (this would typically come from a database)
references = []

@app.route('/')
def index():
    student_name = "Your Name"
    student_id = "Your Student ID"
    github_link = "https://github.com/yourusername/your-repo"
    return render_template('index.html', name=student_name, student_id=student_id, github_link=github_link)

@app.route('/about')
def about():
    return render_template('about.html')

import psycopg2

@app.route('/myresearch')
def myresearch():
    conn = psycopg2.connect(
        host="db",
        database="your_db_name",      # เปลี่ยนให้ตรงกับ docker-compose.yml
        user="your_db_user",        # เปลี่ยนให้ตรงกับ docker-compose.yml
        password="your_db_password" # เปลี่ยนให้ตรงกับ docker-compose.yml
    )
    cur = conn.cursor()
    cur.execute("SELECT cite, pdf_url FROM reference")
    references = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('myresearch.html', references=references)

import os
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/reference', methods=['GET', 'POST'])
def reference():
    if request.method == 'POST':
        title = request.form['title']
        pdf_url = request.form.get('pdf_url')
        pdf_file = request.files.get('pdf_file')
        file_path = None

        if pdf_file and pdf_file.filename:
            filename = secure_filename(pdf_file.filename)
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            pdf_file.save(file_path)

        references.append({
            'title': title,
            'pdf_url': pdf_url,
            'pdf_file': file_path  # เก็บ path ไว้
        })
        return redirect(url_for('reference'))
    return render_template('reference.html', references=references)


@app.route('/reference/delete/<int:index>')
def delete_reference(index):
    if 0 <= index < len(references):
        del references[index]
    return redirect(url_for('myresearch'))

@app.route('/reference/edit/<int:index>', methods=['GET', 'POST'])
def edit_reference(index):
    if request.method == 'POST':
        title = request.form['title']
        pdf_link = request.form['pdf_link']
        if 0 <= index < len(references):
            references[index] = {'title': title, 'pdf_link': pdf_link}
        return redirect(url_for('myresearch'))
    reference = references[index] if 0 <= index < len(references) else {}
    return render_template('reference.html', reference=reference, edit=True)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)