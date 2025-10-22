from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///customers.db'
db = SQLAlchemy(app)

class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # Customer Info
    ten_kh = db.Column(db.String(100), nullable=False)
    gioi_tinh = db.Column(db.String(10))
    cmnd = db.Column(db.String(20))
    ngay_sinh = db.Column(db.Date)
    family_relation = db.Column(db.String(50))
    agency = db.Column(db.String(100))
    so_hop_dong = db.Column(db.String(50))
    ten_cong_ty = db.Column(db.String(200))
    dia_chi_cong_ty = db.Column(db.String(200))
    quan_huyen = db.Column(db.String(100))
    tinh_tp = db.Column(db.String(100))
    group = db.Column(db.String(50))
    
    # Loan Info
    loan_id = db.Column(db.String(50))
    contract_date = db.Column(db.Date)
    current_account = db.Column(db.String(50))
    dpd_current = db.Column(db.Integer)
    mob = db.Column(db.Integer)
    so_tien_vay = db.Column(db.Float)
    so_ky_han_vay = db.Column(db.Integer)
    obs_due_no = db.Column(db.Float)
    ngay_de_nghi_thanh_toan = db.Column(db.Date)
    so_ngay_tre_han = db.Column(db.Integer)
    so_tien_phai_dong_hang_thang = db.Column(db.Float)
    assign_invalid_date = db.Column(db.Date)
    so_tien_phat_phat_sinh = db.Column(db.Float)
    so_tien_lai_phat_sinh = db.Column(db.Float)
    so_tien_no_goc_da_phat_sinh = db.Column(db.Float)
    pos_assign = db.Column(db.Float)
    tong_so_tien_thanh_toan = db.Column(db.Float)
    last_result_final = db.Column(db.String(50))
    
    # Payment Info
    first_paid_date = db.Column(db.Date)
    so_tai_khoan = db.Column(db.String(50))
    so_tien_thanh_toan_gan_nhat = db.Column(db.Float)
    ngay_thanh_toan_gan_nhat = db.Column(db.Date)
    disbursement_date = db.Column(db.Date)
    cif = db.Column(db.String(50))
    due_date_overdue = db.Column(db.Date)
    ngay_den_han_chu_ky_tiep_theo = db.Column(db.Date)
    so_tien_phai_dong_trong_chu_ky_tiep_theo = db.Column(db.Float)
    future_prin_amt = db.Column(db.Float)
    remain_prin = db.Column(db.Float)
    pos_bom = db.Column(db.Float)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    customers = Customer.query.all()
    return render_template('index.html', customers=customers)

@app.route('/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':
        customer = Customer(
            ten_kh=request.form['ten_kh'],
            gioi_tinh=request.form['gioi_tinh'],
            cmnd=request.form['cmnd'],
            ngay_sinh=datetime.strptime(request.form['ngay_sinh'], '%Y-%m-%d') if request.form['ngay_sinh'] else None,
            family_relation=request.form['family_relation'],
            agency=request.form['agency'],
            so_hop_dong=request.form['so_hop_dong'],
            ten_cong_ty=request.form['ten_cong_ty'],
            dia_chi_cong_ty=request.form['dia_chi_cong_ty'],
            quan_huyen=request.form['quan_huyen'],
            tinh_tp=request.form['tinh_tp'],
            group=request.form['group'],
            loan_id=request.form['loan_id'],
            contract_date=datetime.strptime(request.form['contract_date'], '%Y-%m-%d') if request.form['contract_date'] else None,
            current_account=request.form['current_account'],
            dpd_current=int(request.form['dpd_current']) if request.form['dpd_current'] else None,
            mob=int(request.form['mob']) if request.form['mob'] else None,
            so_tien_vay=float(request.form['so_tien_vay']) if request.form['so_tien_vay'] else None,
            so_ky_han_vay=int(request.form['so_ky_han_vay']) if request.form['so_ky_han_vay'] else None,
            obs_due_no=float(request.form['obs_due_no']) if request.form['obs_due_no'] else None,
            ngay_de_nghi_thanh_toan=datetime.strptime(request.form['ngay_de_nghi_thanh_toan'], '%Y-%m-%d') if request.form['ngay_de_nghi_thanh_toan'] else None,
            so_ngay_tre_han=int(request.form['so_ngay_tre_han']) if request.form['so_ngay_tre_han'] else None,
            so_tien_phai_dong_hang_thang=float(request.form['so_tien_phai_dong_hang_thang']) if request.form['so_tien_phai_dong_hang_thang'] else None,
            assign_invalid_date=datetime.strptime(request.form['assign_invalid_date'], '%Y-%m-%d') if request.form['assign_invalid_date'] else None,
            so_tien_phat_phat_sinh=float(request.form['so_tien_phat_phat_sinh']) if request.form['so_tien_phat_phat_sinh'] else None,
            so_tien_lai_phat_sinh=float(request.form['so_tien_lai_phat_sinh']) if request.form['so_tien_lai_phat_sinh'] else None,
            so_tien_no_goc_da_phat_sinh=float(request.form['so_tien_no_goc_da_phat_sinh']) if request.form['so_tien_no_goc_da_phat_sinh'] else None,
            pos_assign=float(request.form['pos_assign']) if request.form['pos_assign'] else None,
            tong_so_tien_thanh_toan=float(request.form['tong_so_tien_thanh_toan']) if request.form['tong_so_tien_thanh_toan'] else None,
            last_result_final=request.form['last_result_final'],
            first_paid_date=datetime.strptime(request.form['first_paid_date'], '%Y-%m-%d') if request.form['first_paid_date'] else None,
            so_tai_khoan=request.form['so_tai_khoan'],
            so_tien_thanh_toan_gan_nhat=float(request.form['so_tien_thanh_toan_gan_nhat']) if request.form['so_tien_thanh_toan_gan_nhat'] else None,
            ngay_thanh_toan_gan_nhat=datetime.strptime(request.form['ngay_thanh_toan_gan_nhat'], '%Y-%m-%d') if request.form['ngay_thanh_toan_gan_nhat'] else None,
            disbursement_date=datetime.strptime(request.form['disbursement_date'], '%Y-%m-%d') if request.form['disbursement_date'] else None,
            cif=request.form['cif'],
            due_date_overdue=datetime.strptime(request.form['due_date_overdue'], '%Y-%m-%d') if request.form['due_date_overdue'] else None,
            ngay_den_han_chu_ky_tiep_theo=datetime.strptime(request.form['ngay_den_han_chu_ky_tiep_theo'], '%Y-%m-%d') if request.form['ngay_den_han_chu_ky_tiep_theo'] else None,
            so_tien_phai_dong_trong_chu_ky_tiep_theo=float(request.form['so_tien_phai_dong_trong_chu_ky_tiep_theo']) if request.form['so_tien_phai_dong_trong_chu_ky_tiep_theo'] else None,
            future_prin_amt=float(request.form['future_prin_amt']) if request.form['future_prin_amt'] else None,
            remain_prin=float(request.form['remain_prin']) if request.form['remain_prin'] else None,
            pos_bom=float(request.form['pos_bom']) if request.form['pos_bom'] else None
        )
        db.session.add(customer)
        db.session.commit()
        flash('Customer added successfully!')
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_customer(id):
    customer = Customer.query.get_or_404(id)
    if request.method == 'POST':
        customer.ten_kh = request.form['ten_kh']
        customer.gioi_tinh = request.form['gioi_tinh']
        customer.cmnd = request.form['cmnd']
        customer.ngay_sinh = datetime.strptime(request.form['ngay_sinh'], '%Y-%m-%d') if request.form['ngay_sinh'] else None
        customer.family_relation = request.form['family_relation']
        customer.agency = request.form['agency']
        customer.so_hop_dong = request.form['so_hop_dong']
        customer.ten_cong_ty = request.form['ten_cong_ty']
        customer.dia_chi_cong_ty = request.form['dia_chi_cong_ty']
        customer.quan_huyen = request.form['quan_huyen']
        customer.tinh_tp = request.form['tinh_tp']
        customer.group = request.form['group']
        customer.loan_id = request.form['loan_id']
        customer.contract_date = datetime.strptime(request.form['contract_date'], '%Y-%m-%d') if request.form['contract_date'] else None
        customer.current_account = request.form['current_account']
        customer.dpd_current = int(request.form['dpd_current']) if request.form['dpd_current'] else None
        customer.mob = int(request.form['mob']) if request.form['mob'] else None
        customer.so_tien_vay = float(request.form['so_tien_vay']) if request.form['so_tien_vay'] else None
        customer.so_ky_han_vay = int(request.form['so_ky_han_vay']) if request.form['so_ky_han_vay'] else None
        customer.obs_due_no = float(request.form['obs_due_no']) if request.form['obs_due_no'] else None
        customer.ngay_de_nghi_thanh_toan = datetime.strptime(request.form['ngay_de_nghi_thanh_toan'], '%Y-%m-%d') if request.form['ngay_de_nghi_thanh_toan'] else None
        customer.so_ngay_tre_han = int(request.form['so_ngay_tre_han']) if request.form['so_ngay_tre_han'] else None
        customer.so_tien_phai_dong_hang_thang = float(request.form['so_tien_phai_dong_hang_thang']) if request.form['so_tien_phai_dong_hang_thang'] else None
        customer.assign_invalid_date = datetime.strptime(request.form['assign_invalid_date'], '%Y-%m-%d') if request.form['assign_invalid_date'] else None
        customer.so_tien_phat_phat_sinh = float(request.form['so_tien_phat_phat_sinh']) if request.form['so_tien_phat_phat_sinh'] else None
        customer.so_tien_lai_phat_sinh = float(request.form['so_tien_lai_phat_sinh']) if request.form['so_tien_lai_phat_sinh'] else None
        customer.so_tien_no_goc_da_phat_sinh = float(request.form['so_tien_no_goc_da_phat_sinh']) if request.form['so_tien_no_goc_da_phat_sinh'] else None
        customer.pos_assign = float(request.form['pos_assign']) if request.form['pos_assign'] else None
        customer.tong_so_tien_thanh_toan = float(request.form['tong_so_tien_thanh_toan']) if request.form['tong_so_tien_thanh_toan'] else None
        customer.last_result_final = request.form['last_result_final']
        customer.first_paid_date = datetime.strptime(request.form['first_paid_date'], '%Y-%m-%d') if request.form['first_paid_date'] else None
        customer.so_tai_khoan = request.form['so_tai_khoan']
        customer.so_tien_thanh_toan_gan_nhat = float(request.form['so_tien_thanh_toan_gan_nhat']) if request.form['so_tien_thanh_toan_gan_nhat'] else None
        customer.ngay_thanh_toan_gan_nhat = datetime.strptime(request.form['ngay_thanh_toan_gan_nhat'], '%Y-%m-%d') if request.form['ngay_thanh_toan_gan_nhat'] else None
        customer.disbursement_date = datetime.strptime(request.form['disbursement_date'], '%Y-%m-%d') if request.form['disbursement_date'] else None
        customer.cif = request.form['cif']
        customer.due_date_overdue = datetime.strptime(request.form['due_date_overdue'], '%Y-%m-%d') if request.form['due_date_overdue'] else None
        customer.ngay_den_han_chu_ky_tiep_theo = datetime.strptime(request.form['ngay_den_han_chu_ky_tiep_theo'], '%Y-%m-%d') if request.form['ngay_den_han_chu_ky_tiep_theo'] else None
        customer.so_tien_phai_dong_trong_chu_ky_tiep_theo = float(request.form['so_tien_phai_dong_trong_chu_ky_tiep_theo']) if request.form['so_tien_phai_dong_trong_chu_ky_tiep_theo'] else None
        customer.future_prin_amt = float(request.form['future_prin_amt']) if request.form['future_prin_amt'] else None
        customer.remain_prin = float(request.form['remain_prin']) if request.form['remain_prin'] else None
        customer.pos_bom = float(request.form['pos_bom']) if request.form['pos_bom'] else None
        
        db.session.commit()
        flash('Customer updated successfully!')
        return redirect(url_for('index'))
    return render_template('edit.html', customer=customer)

@app.route('/delete/<int:id>')
def delete_customer(id):
    customer = Customer.query.get_or_404(id)
    db.session.delete(customer)
    db.session.commit()
    flash('Customer deleted successfully!')
    return redirect(url_for('index'))

@app.route('/view/<int:id>')
def view_customer(id):
    customer = Customer.query.get_or_404(id)
    return render_template('view.html', customer=customer)

if __name__ == '__main__':
    app.run(debug=True) 