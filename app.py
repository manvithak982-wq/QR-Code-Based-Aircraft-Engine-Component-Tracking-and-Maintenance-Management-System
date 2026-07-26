from flask import Flask, render_template, request, redirect, flash
from database import get_connection
import qrcode
import os

app = Flask(__name__)
app.secret_key = "halproject123"

# Create QR folder if it doesn't exist
if not os.path.exists("static/qr_codes"):
    os.makedirs("static/qr_codes")


# ---------------------- HOME ----------------------

@app.route('/')
def home():
    return render_template("login.html")


# ---------------------- LOGIN ----------------------

@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']
    designation = request.form['designation']

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE username=%s
        AND password=%s
        AND designation=%s
    """, (username, password, designation))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        return redirect('/dashboard')
    else:
        return render_template(
            "login.html",
            error="Invalid Username, Password or Designation"
        )


# ---------------------- DASHBOARD ----------------------

@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")


# ---------------------- ADD COMPONENT ----------------------

@app.route('/add')
def add():
    return render_template("add.html")


# ---------------------- SAVE COMPONENT ----------------------

@app.route('/save', methods=['POST'])
def save():

    component_id = request.form['component_id']
    component_name = request.form['component_name']
    engine_no = request.form['engine_no']
    aircraft_model = request.form['aircraft_model']
    installation_date = request.form['installation_date']
    maintenance_status = request.form['maintenance_status']
    next_service = request.form['next_service']
    remarks = request.form['remarks']

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO component
    (component_id,
     component_name,
     engine_no,
     aircraft_model,
     installation_date,
     maintenance_status,
     next_service,
     remarks)

    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        component_id,
        component_name,
        engine_no,
        aircraft_model,
        installation_date,
        maintenance_status,
        next_service,
        remarks
    )

    cursor.execute(sql, values)
    conn.commit()

    # ---------- Generate QR Code ----------
    # Generate QR Code

    qr_data = (
        f"ID: {component_id}\n"
        f"Name: {component_name}\n"
        f"Engine: {engine_no}\n"
        f"Aircraft: {aircraft_model}"
    )

    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )

    qr.add_data(qr_data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(f"static/qr_codes/{component_id}.png")

    cursor.close()
    conn.close()

    flash("Component Added Successfully!")

    return redirect('/display')


# ---------------------- DISPLAY ----------------------

@app.route('/display')
def display():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM component")

    components = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "display.html",
        components=components
    )
# ---------------------- DELETE COMPONENT ----------------------

@app.route('/delete/<component_id>')
def delete(component_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM component WHERE component_id=%s",
        (component_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    flash("Component Deleted Successfully!")

    return redirect('/display')


# ---------------------- COMPONENT DETAILS ----------------------

@app.route('/component/<component_id>')
def component(component_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM component WHERE component_id=%s",
        (component_id,)
    )

    component = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        "component.html",
        component=component
    )


# ---------------------- EDIT COMPONENT ----------------------

@app.route('/edit/<component_id>')
def edit(component_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM component WHERE component_id=%s",
        (component_id,)
    )

    component = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        "update.html",
        component=component
    )


# ---------------------- UPDATE COMPONENT ----------------------

@app.route('/update', methods=['POST'])
def update():

    component_id = request.form['component_id']
    maintenance_status = request.form['maintenance_status']
    next_service = request.form['next_service']
    remarks = request.form['remarks']

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    UPDATE component
    SET maintenance_status=%s,
        next_service=%s,
        remarks=%s
    WHERE component_id=%s
    """

    cursor.execute((
        sql
    ), (
        maintenance_status,
        next_service,
        remarks,
        component_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    flash("Component Updated Successfully!")

    return redirect('/display')


# ---------------------- SEARCH PAGE ----------------------

@app.route('/search')
def search():
    return render_template("search.html")


# ---------------------- SEARCH RESULT ----------------------

@app.route('/search_result', methods=['POST'])
def search_result():

    component_id = request.form['component_id']
    engine_no = request.form['engine_no']

    conn = get_connection()
    cursor = conn.cursor()

    if component_id != "":

        cursor.execute(
            "SELECT * FROM component WHERE component_id=%s",
            (component_id,)
        )

    elif engine_no != "":

        cursor.execute(
            "SELECT * FROM component WHERE engine_no=%s",
            (engine_no,)
        )

    else:

        cursor.close()
        conn.close()

        return render_template(
            "component.html",
            component=None
        )

    component = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        "component.html",
        component=component
    )


# ---------------------- LOGOUT ----------------------

@app.route('/logout')
def logout():
    return redirect('/')


# ---------------------- RUN APPLICATION ----------------------

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)