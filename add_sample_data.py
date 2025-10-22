from app import app, db, Customer
from datetime import datetime, timedelta

def add_sample_data():
    with app.app_context():
        # Clear existing data
        Customer.query.delete()
        
        # Sample data
        customers = [
            Customer(
                ten_kh="Nguyễn Văn A",
                gioi_tinh="Nam",
                cmnd="123456789",
                ngay_sinh=datetime(1990, 1, 1),
                family_relation="Chủ hộ",
                agency="Chi nhánh Hà Nội",
                so_hop_dong="HD001",
                ten_cong_ty="Công ty TNHH ABC",
                dia_chi_cong_ty="123 Đường ABC",
                quan_huyen="Cầu Giấy",
                tinh_tp="Hà Nội",
                group="Nhóm 1",
                loan_id="LOAN001",
                contract_date=datetime(2023, 1, 1),
                current_account="1234567890",
                dpd_current=0,
                mob=12,
                so_tien_vay=100000000,
                so_ky_han_vay=12,
                obs_due_no=0,
                ngay_de_nghi_thanh_toan=datetime(2024, 1, 1),
                so_ngay_tre_han=0,
                so_tien_phai_dong_hang_thang=10000000,
                assign_invalid_date=None,
                so_tien_phat_phat_sinh=0,
                so_tien_lai_phat_sinh=0,
                so_tien_no_goc_da_phat_sinh=0,
                pos_assign=100000000,
                tong_so_tien_thanh_toan=120000000,
                last_result_final="Good",
                first_paid_date=datetime(2023, 2, 1),
                so_tai_khoan="9876543210",
                so_tien_thanh_toan_gan_nhat=10000000,
                ngay_thanh_toan_gan_nhat=datetime(2023, 12, 1),
                disbursement_date=datetime(2023, 1, 1),
                cif="CIF001",
                due_date_overdue=None,
                ngay_den_han_chu_ky_tiep_theo=datetime(2024, 1, 1),
                so_tien_phai_dong_trong_chu_ky_tiep_theo=10000000,
                future_prin_amt=0,
                remain_prin=0,
                pos_bom=100000000
            ),
            Customer(
                ten_kh="Trần Thị B",
                gioi_tinh="Nữ",
                cmnd="987654321",
                ngay_sinh=datetime(1992, 5, 15),
                family_relation="Vợ",
                agency="Chi nhánh TP.HCM",
                so_hop_dong="HD002",
                ten_cong_ty="Công ty TNHH XYZ",
                dia_chi_cong_ty="456 Đường XYZ",
                quan_huyen="Quận 1",
                tinh_tp="TP.HCM",
                group="Nhóm 2",
                loan_id="LOAN002",
                contract_date=datetime(2023, 3, 1),
                current_account="0987654321",
                dpd_current=5,
                mob=9,
                so_tien_vay=150000000,
                so_ky_han_vay=12,
                obs_due_no=5000000,
                ngay_de_nghi_thanh_toan=datetime(2024, 3, 1),
                so_ngay_tre_han=5,
                so_tien_phai_dong_hang_thang=15000000,
                assign_invalid_date=None,
                so_tien_phat_phat_sinh=250000,
                so_tien_lai_phat_sinh=500000,
                so_tien_no_goc_da_phat_sinh=5000000,
                pos_assign=150000000,
                tong_so_tien_thanh_toan=180000000,
                last_result_final="Warning",
                first_paid_date=datetime(2023, 4, 1),
                so_tai_khoan="1234567890",
                so_tien_thanh_toan_gan_nhat=15000000,
                ngay_thanh_toan_gan_nhat=datetime(2023, 11, 1),
                disbursement_date=datetime(2023, 3, 1),
                cif="CIF002",
                due_date_overdue=datetime(2023, 12, 1),
                ngay_den_han_chu_ky_tiep_theo=datetime(2024, 3, 1),
                so_tien_phai_dong_trong_chu_ky_tiep_theo=15000000,
                future_prin_amt=5000000,
                remain_prin=5000000,
                pos_bom=150000000
            )
        ]
        
        # Add customers to database
        for customer in customers:
            db.session.add(customer)
        
        db.session.commit()
        print("Sample data added successfully!")

if __name__ == "__main__":
    add_sample_data() 