from flask import Flask, render_template, request, redirect, url_for, flash
from models import User, Incident

app = Flask(__name__)
app.secret_key = "sim_secure_encryption_key_2026"

users_db = {
    "admin": User(1, "admin", "Admin", "admin@sim.edu"),
    "student1": User(2, "student1", "Student", "student@villa.edu")
}

incidents_db = [
    Incident(1, "Stealing/Theft", "Villa A Court", "Laptop and phone stolen through the window.", "student1"),
    Incident(2, "Stabbing", "Campus Main Gate", "Armed robbery clash causing physical injury.", "admin")
]

@app.route('/')
def index():
    counts = {
        "Total": len(incidents_db),
        "Theft": len([i for i in incidents_db if "Theft" in i.crime_type]),
        "Violent": len([i for i in incidents_db if i.crime_type in ["Stabbing", "Raping", "Murder"]])
    }
    return render_template('dashboard.html', incidents=incidents_db, counts=counts)

@app.route('/report', methods=['GET', 'POST'])
def report_incident():
    if request.method == 'POST':
        crime_type = request.form.get('crime_type')
        location = request.form.get('location')
        description = request.form.get('description')
        reporter = request.form.get('reporter', 'Anonymous_User')
        
        if not crime_type or not location:
            return redirect(url_for('report_incident'))
            
        new_id = len(incidents_db) + 1
        incidents_db.append(Incident(new_id, crime_type, location, description, reporter))
        return redirect(url_for('index'))
        
    return render_template('report.html')

if __name__ == '__main__':
    app.run(debug=True)
