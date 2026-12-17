import os
from flask import Flask, render_template, request, jsonify
from calculations import gpa, percentage

app = Flask(__name__)
VERSION = '1.0'

@app.get('/health')
def health():
    return jsonify(status='ok', version=VERSION, build=os.getenv('BUILD_ID', 'local'))

@app.route('/', methods=['GET', 'POST'])
def home():
    module = result = error = None
    if request.method == 'POST':
        module = request.form.get('module')
        try:
            if module == 'gpa':
                result = f'{gpa(request.form.getlist("credits"), request.form.getlist("grades")):.2f} / 4.00'
            elif module in ('attendance', 'marks'):
                p = percentage(request.form.get('achieved'), request.form.get('total'))
                result = f'{p:.2f}%'
            else:
                raise ValueError('Unknown module.')
        except ValueError as exc:
            error = str(exc)
    return render_template('index.html', version=VERSION, build=os.getenv('BUILD_ID', 'local'), module=module, result=result, error=error)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=int(os.getenv('PORT', '5000')))
