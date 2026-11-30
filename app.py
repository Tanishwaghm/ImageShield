from flask import Flask, render_template, request, send_file
import io
import encryt  # Importing our module

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    mode = request.form.get('mode') # 'encrypt' or 'decrypt'
    password = request.form.get('password')
    file = request.files.get('file')
    
    if not file or not password:
        return "Missing data", 400

    file_bytes = file.read()
    
    try:
        if mode == 'encrypt':
            result = encryt.protect_image(file_bytes, password)
            filename = "protected.enc"
        else:
            result = encryt.recover_image(file_bytes, password)
            filename = "recovered_image.png"

        return send_file(io.BytesIO(result), as_attachment=True, download_name=filename)
    except Exception:
        return "Action failed. Check your password.", 403

if __name__ == '__main__':
    app.run(debug=True)