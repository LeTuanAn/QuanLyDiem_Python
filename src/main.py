
import csv
from pathlib import Path


# ==========================================
# HAM 1: DOC DU LIEU SINH VIEN TU FILE CSV
# ==========================================
def doc_du_lieu(duong_dan):
    danh_sach = []

    with open(duong_dan, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        # Kiem tra tieu de CSV
        cac_cot = ["ma_sv", "ho_ten", "diem_python", "diem_cSDL"]

        if reader.fieldnames != cac_cot:
            raise ValueError("File CSV co tieu de khong dung!")

        # Doc tung dong du lieu
        for dong, row in enumerate(reader, start=2):

            # Bo qua dong trong
            if not any(value and value.strip() for value in row.values() if isinstance(value, str)):
                continue

            try:
                ma_sv = row["ma_sv"].strip()
                ho_ten = row["ho_ten"].strip()

                diem_python = float(row["diem_python"])
                diem_csdl = float(row["diem_cSDL"])

                # Kiem tra ma sinh vien va ho ten
                if not ma_sv or not ho_ten:
                    raise ValueError("Thieu ma sinh vien hoac ho ten!")

                # Kiem tra diem Python
                if not (0 <= diem_python <= 10):
                    raise ValueError("Diem Python phai tu 0 den 10!")

                # Kiem tra diem CSDL
                if not (0 <= diem_csdl <= 10):
                    raise ValueError("Diem CSDL phai tu 0 den 10!")

                # Tao thong tin sinh vien
                sinh_vien = {
                    "ma_sv": ma_sv,
                    "ho_ten": ho_ten,
                    "diem_python": diem_python,
                    "diem_cSDL": diem_csdl
                }

                danh_sach.append(sinh_vien)

            except (ValueError, TypeError, KeyError, AttributeError) as e:
                raise ValueError(f"Loi du lieu tai dong {dong}: {e}")

    # Kiem tra danh sach sinh vien
    if not danh_sach:
        raise ValueError("File CSV khong co du lieu sinh vien!")

    return danh_sach


# ==========================================
# HAM 2: TINH DIEM TRUNG BINH
# ==========================================
def tinh_diem_trung_binh(diem_python, diem_csdl):
    return (diem_python + diem_csdl) / 2


# ==========================================
# HAM 3: XEP LOAI SINH VIEN
# ==========================================
def xep_loai(diem_tb):

    if diem_tb >= 8.0:
        return "Gioi"

    elif diem_tb >= 6.5:
        return "Kha"

    elif diem_tb >= 5.0:
        return "Trung binh"

    else:
        return "Yeu"


# ==========================================
# HAM 4: GHI BAO CAO VAO FILE TXT
# ==========================================
def ghi_bao_cao(danh_sach, duong_dan):

    # Tim diem trung binh cao nhat
    diem_cao_nhat = max(sv["diem_tb"] for sv in danh_sach)

    # Tim tat ca sinh vien co diem cao nhat
    sinh_vien_cao_nhat = [
        sv for sv in danh_sach
        if sv["diem_tb"] == diem_cao_nhat
    ]

    # Ghi bao cao vao file
    with open(duong_dan, mode="w", encoding="utf-8") as file:

        file.write("========== BAO CAO QUAN LY DIEM ==========\n")

        file.write(f"Tong so sinh vien: {len(danh_sach)}\n")

        file.write(f"Diem trung binh cao nhat: {diem_cao_nhat:.2f}\n")

        file.write("\nSINH VIEN DAT KET QUA CAO NHAT:\n")

        for sv in sinh_vien_cao_nhat:

            file.write(f"Ma sinh vien: {sv['ma_sv']}\n")
            file.write(f"Ho ten: {sv['ho_ten']}\n")
            file.write(f"Diem Python: {sv['diem_python']:.2f}\n")
            file.write(f"Diem CSDL: {sv['diem_cSDL']:.2f}\n")
            file.write(f"Diem trung binh: {sv['diem_tb']:.2f}\n")
            file.write(f"Xep loai: {sv['xep_loai']}\n")

            file.write("------------------------------------------\n")

    print("\nDa luu bao cao vao:", duong_dan)


# ==========================================
# HAM 5: CHUONG TRINH CHINH
# ==========================================
def main():

    # Xac dinh thu muc du an
    thu_muc_du_an = Path(__file__).resolve().parent.parent

    # Duong dan file CSV
    duong_dan = thu_muc_du_an / "data" / "sinhvien.csv"

    try:

        # Doc du lieu sinh vien
        danh_sach = doc_du_lieu(duong_dan)

        print("\n========== QUAN LY DIEM SINH VIEN ==========")

        print("-" * 95)

        # Hien thi tieu de bang
        print(
            f"{'Ma SV':<10}"
            f"{'Ho ten':<20}"
            f"{'Diem Python':<15}"
            f"{'Diem CSDL':<15}"
            f"{'Diem TB':<12}"
            f"{'Xep loai':<15}"
        )

        print("-" * 95)

        # Tinh diem va hien thi tung sinh vien
        for sv in danh_sach:

            diem_tb = tinh_diem_trung_binh(
                sv["diem_python"],
                sv["diem_cSDL"]
            )

            loai = xep_loai(diem_tb)

            # Luu diem trung binh va xep loai
            sv["diem_tb"] = diem_tb
            sv["xep_loai"] = loai

            # Hien thi thong tin
            print(
                f"{sv['ma_sv']:<10}"
                f"{sv['ho_ten']:<20}"
                f"{sv['diem_python']:<15.2f}"
                f"{sv['diem_cSDL']:<15.2f}"
                f"{diem_tb:<12.2f}"
                f"{loai:<15}"
            )

        print("-" * 95)

        # Tim sinh vien co diem trung binh cao nhat
        diem_cao_nhat = max(
            sv["diem_tb"] for sv in danh_sach
        )

        print("\n===== SINH VIEN CO DIEM TRUNG BINH CAO NHAT =====")

        for sv in danh_sach:

            if sv["diem_tb"] == diem_cao_nhat:

                print(f"Ma sinh vien: {sv['ma_sv']}")
                print(f"Ho ten: {sv['ho_ten']}")
                print(f"Diem trung binh: {sv['diem_tb']:.2f}")
                print(f"Xep loai: {sv['xep_loai']}")
                print("-" * 40)

        # Tao duong dan file bao cao
        thu_muc_ket_qua = thu_muc_du_an / "result"

        # Dam bao thu muc result ton tai
        thu_muc_ket_qua.mkdir(parents=True, exist_ok=True)

        duong_dan_bao_cao = thu_muc_ket_qua / "baocao.txt"

        # Goi ham ghi bao cao
        ghi_bao_cao(danh_sach, duong_dan_bao_cao)

    except FileNotFoundError:
        print("Loi: Khong tim thay file sinhvien.csv!")

    except ValueError as e:
        print(f"Loi du lieu: {e}")

    except OSError as e:
        print(f"Loi khi doc hoac ghi file: {e}")


# ==========================================
# CHAY CHUONG TRINH
# ==========================================
if __name__ == "__main__":
    main()

