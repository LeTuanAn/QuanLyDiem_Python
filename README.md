QUAN LY DIEM SINH VIEN
1. Ten du an

QuanLyDiem_Python

Du an duoc xay dung bang Python 3 tren moi truong Linux/Ubuntu, dung de quan ly diem sinh vien.

Chuc nang chinh
Doc danh sach sinh vien tu file CSV.
Hien thi ma sinh vien, ho ten va diem cac mon hoc.
Tinh diem trung binh cua sinh vien.
Xep loai hoc luc theo diem trung binh.
Tim sinh vien co diem trung binh cao nhat.
Kiem tra du lieu dau vao va xu ly loi.
Luu bao cao ket qua vao file TXT.
Kiem thu cac ham tinh diem va xep loai bang unittest.
2. Yeu cau moi truong
He dieu hanh: Linux/Ubuntu.
Ngon ngu lap trinh: Python 3.
Cong cu quan ly ma nguon: Git.
Tai khoan GitHub de luu tru va chia se du an.

Kiem tra phien ban Python:

bash
python3 --version


Kiem tra Git:

bash
git --version

3. Cau truc thu muc du an
text
QuanLyDiem_Python/
├── data/
│   └── sinhvien.csv
├── result/
│   └── baocao.txt
├── src/
│   └── main.py
├── tests/
│   └── test_main.py
├── .gitignore
├── LICENSE
└── README.md

Mo ta cac tep va thu muc
data/: Chua du lieu sinh vien.
sinhvien.csv: Tep du lieu diem sinh vien.
src/: Chua ma nguon chuong trinh.
main.py: Chuong trinh quan ly diem sinh vien.
tests/: Chua cac tep kiem thu.
test_main.py: Kiem thu ham tinh diem trung binh va xep loai.
result/: Chua ket qua bao cao.
baocao.txt: Bao cao thong ke diem sinh vien.
.gitignore: Loai tru cac tep khong can dua len Git.
LICENSE: Tep giay phep cua du an.
4. Dinh dang du lieu dau vao

Du lieu sinh vien duoc luu trong tep:

data/sinhvien.csv

Tep CSV su dung dau phay de ngan cach cac cot.

Cac cot du lieu
Ten cot	Y nghia
ma_sv	Ma sinh vien
ho_ten	Ho va ten sinh vien
diem_python	Diem mon Python
diem_cSDL	Diem mon Co so du lieu
Vi du du lieu
csv
ma_sv,ho_ten,diem_python,diem_cSDL
SV01,Nguyen An,8.0,7.5
SV02,Tran Binh,9.0,8.5
SV03,Le Chi,7.0,8.0
SV04,Pham Dung,6.5,7.0
SV05,Hoang Giang,8.5,9.0


Diem cac mon hoc phai nam trong khoang tu 0 den 10.

Cach tinh diem trung binh

Diem trung binh duoc tinh theo cong thuc:

Diem trung binh = (Diem Python + Diem CSDL) / 2

Quy tac xep loai
Gioi: Diem trung binh tu 8.0 tro len.
Kha: Diem trung binh tu 6.5 den duoi 8.0.
Trung binh: Diem trung binh tu 5.0 den duoi 6.5.
Yeu: Diem trung binh duoi 5.0.
5. Huong dan chay chuong trinh

Mo Terminal va di den thu muc du an:

bash
cd QuanLyDiem_Python


Chay chuong trinh:

bash
python3 src/main.py


Sau khi chay, chuong trinh se:

Doc du lieu sinh vien tu file CSV.
Tinh diem trung binh va xep loai.
Hien thi danh sach sinh vien.
Tim sinh vien co diem trung binh cao nhat.
Tao bao cao tai result/baocao.txt.
6. Huong dan chay kiem thu

Chay lenh:

bash
python3 -m unittest discover -s tests


Neu cac phep kiem thu thanh cong, ket qua hien thi:

text
Ran 6 tests

OK

7. Vi du ket qua chuong trinh

Voi du lieu mau o tren, chuong trinh tinh duoc:

Tong so sinh vien: 5.
Diem trung binh cao nhat: 8.75.
Sinh vien dat diem cao nhat: SV02 - Tran Binh.
Sinh vien dat diem cao nhat: SV05 - Hoang Giang.
Vi du bao cao

Tep result/baocao.txt co noi dung thong ke:

text
========== BAO CAO QUAN LY DIEM ==========
Tong so sinh vien: 5
Diem trung binh cao nhat: 8.75

SINH VIEN DAT KET QUA CAO NHAT:
SV02 - Tran Binh - Diem trung binh: 8.75 - Xep loai: Gioi
SV05 - Hoang Giang - Diem trung binh: 8.75 - Xep loai: Gioi


Xem bao cao bang lenh:

bash
cat result/baocao.txt

8. Thong tin tac gia
Ho va ten: Nguyen Anh Huy
Ma sinh vien: 2400037
Lop: K4828_CNTT1
