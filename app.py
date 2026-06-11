from flask import Flask, render_template, request, redirect, url_for, flash
import random
import string

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Required for flash messages

# Dummy storage for reports
reports = {}

# Dummy user data for login (replace with real DB in production)
users = {
    'admin': {
        'password': 'admin123'
    }
}

# Home Page
@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html')

# Register Page
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        username = request.form['username']
        password = request.form['password']
        confirm = request.form['confirm']

        if password != confirm:
            flash("Passwords do not match. Please try again.")
            return redirect(url_for('register'))

        # Store user (in real app, store in DB)
        users[username] = {'password': password}

        flash("Registered successfully! Please login.")
        return redirect(url_for('login'))

    return render_template('register.html')

# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = users.get(username)

        if user and user['password'] == password:
            flash("Logged in successfully!")
            return redirect(url_for('report'))
        else:
            flash("Login failed. Invalid username or password.")
            return redirect(url_for('login'))

    return render_template('login.html')

# Report Crime Page
@app.route('/report', methods=['GET', 'POST'])
def report():
    if request.method == 'POST':
        crime_type = request.form['type']
        location = request.form['location']
        description = request.form['description']
        file = request.files.get('file')

        # Generate a unique Track ID
        track_id = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

        reports[track_id] = {
            'type': crime_type,
            'location': location,
            'description': description
        }

        flash(f"Crime report submitted successfully. Your Track ID is: {track_id}")
        return redirect(url_for('report'))

    return render_template('report.html')

# Track Report Page
@app.route('/track', methods=['GET', 'POST'])
def track():
    if request.method == 'POST':
        report_id = request.form['report_id'].strip().upper()
        report = reports.get(report_id)

        if report:
            flash(f"Report Found: Type - {report['type']}, Location - {report['location']}, Description - {report['description']}")
        else:
            flash("No report found with that Track ID.")
        return redirect(url_for('track'))

    return render_template('track.html')

# Contact Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        flash("Message sent successfully!")
        return redirect(url_for('contact'))
    return render_template('contact.html')

# Feedback Page
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        flash("Feedback submitted successfully!")
        return redirect(url_for('feedback'))
    return render_template('feedback.html')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)



