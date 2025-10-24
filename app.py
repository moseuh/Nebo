from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/metrics')
def metrics():
    return render_template('metrics.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        flash("Thanks for reaching out! We’ll reply to your query soon.", "success")
        return redirect(url_for('contact'))
    return render_template('contact.html')

@app.route('/how-it-works')
def how_it_works():
    return render_template('how-it-works.html')

@app.route('/download')
def download():
    return redirect("https://play.google.com/store/apps/details?id=com.nebo.savings")

if __name__ == "__main__":
    # Use host='0.0.0.0' so Railway can access your server
    app.run(host="0.0.0.0", port=5000)
