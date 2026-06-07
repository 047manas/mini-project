from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy




local_server = True
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:root@localhost:3306/med'
db = SQLAlchemy(app)
class Pillinfo(db.Model):
    medname = db.Column(db.String(150), primary_key=True)
    meddosage = db.Column(db.String(100), unique=False, nullable=False)
    medcontent = db.Column(db.Integer, unique=False, nullable=False)
    medunits = db.Column(db.Integer, unique=False, nullable=False)
    medexp = db.Column(db.Date, unique=False, nullable=False)

@app.route('/',methods=['GET','POST'])
def login():
    if request.method == 'POST':
        datau = request.form['username']
        datap = request.form['password']
        if datau == 'admin' and datap == '12345':
            return redirect('/inventory')
        else:
            error = 'wrong username or password'
            return render_template('login.html', error=error)
    else:
        return render_template('login.html')
@app.route('/medform',methods=['GET','POST'])
def medform():
    if request.method == 'POST':
        medname = request.form["medicineName"]
        meddosage = request.form["medicineDosage"]
        medcontent = request.form["medicineContent"]
        medunits = request.form["medicineUnit"]
        medexp = request.form["medicineExpDate"]
        existing_med = Pillinfo.query.filter_by(medname=medname).first()
        if existing_med:
            error = f"'{medname}' already exists."
            return render_template('medform.html', error=error)
        entry=Pillinfo(medname=medname,meddosage=meddosage,medcontent=medcontent,medunits=medunits,medexp=medexp)
        db.session.add(entry)
        db.session.commit()
        return redirect('/inventory')
    else:
        return render_template('medform.html')
@app.route('/inventory')
def inventory():
    all_data = Pillinfo.query.all()
    return render_template('inventory.html',meddata=all_data)
@app.route('/update/<string:medname>', methods=['GET', 'POST'])
def update(medname):
    med_data = Pillinfo.query.filter_by(medname=medname).first()

    if request.method == 'POST':
        med_data.medname = request.form['medicineName']
        med_data.meddosage = request.form['medicineDosage']
        med_data.medcontent = request.form['medicineContent']
        med_data.medunits = request.form['medicineUnit']
        med_data.medexp = request.form['medicineExpDate']

        db.session.commit()
        return redirect('/inventory')
    else:
        return render_template('update.html', med_data=med_data)
@app.route('/delete/<string:medname>',methods=['GET','POST'])
def delete(medname):
    del_data = Pillinfo.query.get(medname)
    db.session.delete(del_data)
    db.session.commit()
    return redirect('/inventory')
@app.route('/logout')
def logout():
    return redirect('/login')


@app.route('/medSearch', methods=['GET', 'POST'])
def medSearch():
    if request.method == 'POST':
        search_term = request.form['search']
    else:
        search_term = request.args.get('search', '')

    if search_term:
        all_data = Pillinfo.query.filter(Pillinfo.medname.like(f"%{search_term}%")).all()
    else:
        all_data = Pillinfo.query.all()

    return render_template('inventory.html', meddata=all_data)
if __name__ == '__main__':
    app.run(debug=True)
