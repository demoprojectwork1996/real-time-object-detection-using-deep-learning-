from flask import Flask, render_template, redirect, url_for, request, flash
from flask_login import LoginManager, UserMixin, current_user, login_user, logout_user

app = Flask(__name__)
app.secret_key = 'supersecretkey'

login_manager = LoginManager()
login_manager.init_app(app)

class User(UserMixin):
    def __init__(self, id, username, is_admin=False):
        self.id = id
        self.username = username
        self.is_admin = is_admin

# Dummy user loader
@login_manager.user_loader
def load_user(user_id):
    return User(user_id, "AdminUser", True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/contact_submit', methods=['POST'])
def contact_submit():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    flash(f"Thanks {name}, your message has been sent successfully!", "success")
    return redirect(url_for('contact'))

@app.route('/login')
def login():
    user = User(id=1, username="AdminUser", is_admin=True)
    login_user(user)
    return redirect(url_for('index'))

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/register')
def register():
    return render_template('register.html')

# ✅ Admin Dashboard
@app.route('/admin_dashboard')
def admin_dashboard():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for('index'))

    # Dummy data for template
    users = [
        {"id": 1, "username": "admin", "email": "admin@example.com", "is_admin": True, "created_at": "2025-11-12"},
        {"id": 2, "username": "john", "email": "john@example.com", "is_admin": False, "created_at": "2025-11-10"},
    ]

    messages = [
        {"id": 1, "name": "Alice", "email": "alice@example.com", "subject": "Support", "created_at": "2025-11-11"},
        {"id": 2, "name": "Bob", "email": "bob@example.com", "subject": "Feedback", "created_at": "2025-11-10"},
    ]

    active_sessions = [
        {"id": 1, "user": "admin"},
        {"id": 2, "user": "john"},
    ]

    return render_template(
        'admin_dashboard.html',
        users=users,
        messages=messages,
        active_sessions=active_sessions
    )

# ✅ Placeholder admin pages (to fix BuildError)
@app.route('/admin_users')
def admin_users():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for('index'))
    return "<h1>Manage Users Page</h1><p>Coming soon...</p>"

@app.route('/admin_contacts')
def admin_contacts():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for('index'))
    return "<h1>View Contact Messages Page</h1><p>Coming soon...</p>"

@app.route('/admin_sessions')
def admin_sessions():
    if not current_user.is_authenticated or not current_user.is_admin:
        flash("Access denied. Admins only.", "danger")
        return redirect(url_for('index'))
    return "<h1>Active Sessions Page</h1><p>Coming soon...</p>"

if __name__ == "__main__":
    print("🚀 Starting Flask server...")
    app.run(debug=True)
