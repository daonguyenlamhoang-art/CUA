tickets = []

def tinh_chenh_lech(cam_ket, thuc_te):
    return thuc_te - cam_ket


def xep_loai_sla(chenh_lech):
    if chenh_lech < 0:
        return "Hoàn hảo"
    elif chenh_lech == 0:
        return "Đạt chuẩn"
    elif chenh_lech < 20:
        return "Cảnh báo"
    else:
        return "Nghiêm trọng"

def hien_thi_tickets():
    if len(tickets) == 0:
        print("Danh sách ticket đang trống")
        return

    print("-" * 90)
    print(f"|{'Mã TK'}|{'Nội dung sự cố'}|{'Khách hàng'}|{'Cam kết '}|{'Thực tế'}|{'Chênh lệch'}|{'SLA'}|")
    for ticket in tickets:
        print(f"|{ticket['ma']}|{ticket['noi_dung']}|{ticket['khach_hang']}|{ticket['cam_ket']} phút|{ticket['thuc_te']} phút|{ticket['chenh_lech']} phút|{ticket['sla']}|")
    print("-" * 90)

def them_ticket():
    while True:
        ma = input("Nhập mã ticket :")
        if ma == "":
            print("Mã ticket Không được để trống")
            continue

        trung = False
        for ticket in tickets:
            if ticket["ma"].lower() == ma.lower():
                trung = True
                break

        if trung:
            print("Mã ticket đã tồn tại")
            continue
        break

    while True:
        noi_dung = input("Nhập nội dung sự cố : ")
        if noi_dung == "":
            print("Nội dung khống được để trống ")
            continue
        break

    while True:
        khach_hang = input("Nhập tên khách hàng : ")
        if khach_hang == "":
            print("Tên khách hàng không đượcc để trống")
            continue
        break

    while True:
        try:
            cam_ket = int(input("Nhập thời gian xử lý cam kết (phút) : "))
            if cam_ket <= 0:
                print("Phải lớn hơn 0")
                continue
            break
        except:
            print("Dữ liệu không hợp lệ")

    while True:
        try:
            thuc_te = int(input("Nhập thời gian xử lý thực tế (phút) : "))
            if thuc_te < 0:
                print("Phải >= 0")
                continue
            break
        except:
            print("Dữ liệu không hợp lệ")

    chenh_lech = tinh_chenh_lech(cam_ket, thuc_te)
    sla = xep_loai_sla(chenh_lech)

    ticket = {
        "ma": ma,
        "noi_dung": noi_dung,
        "khach_hang": khach_hang,
        "cam_ket": cam_ket,
        "thuc_te": thuc_te,
        "chenh_lech": chenh_lech,
        "sla": sla
    }

    tickets.append(ticket)
    print("Thêm ticket thành công")

def cap_nhat_ticket():
    if len(tickets) == 0:
        print("Danh sách ticket đang trống")
        return

    ma = input("Nhập mã ticket cần cập nhật : ")

    for ticket in tickets:
        if ticket["ma"].lower() == ma.lower():

            while True:
                noi_dung = input("Nhập nôi dung mới : ")
                if noi_dung == "":
                    print("Không được để trống")
                    continue
                break

            while True:
                try:
                    cam_ket = int(input("Nhập thời gian cam kết mới :"))
                    if cam_ket <= 0:
                        print("Phải lớn hơn  0")
                        continue
                    break
                except:
                    print("Dữ liệu không hợp lệ")

            while True:
                try:
                    thuc_te = int(input("Nhập thời gian thực tế mới : "))
                    if thuc_te < 0:
                        print("Phải >= 0")
                        continue
                    break
                except:
                    print("Dữ liệu không hợp lệ")

            ticket["noi_dung"] = noi_dung
            ticket["cam_ket"] = cam_ket
            ticket["thuc_te"] = thuc_te
            ticket["chenh_lech"] = tinh_chenh_lech(cam_ket, thuc_te)
            ticket["sla"] = xep_loai_sla(ticket["chenh_lech"])

            print("Cập nhật thành công")
            return

    print("Không tìm thấy thấy mã ticket")


def xoa_ticket():
    if len(tickets) == 0:
        print("Danh sách ticket đang trống")
        return

    ma = input("Nhập mã khách hàng muốn xóa : ")

    for ticket in tickets:
        if ticket["ma"].lower() == ma.lower():

            xac_nhan = input("Bạn có chắc về hỗ trợ này không (Y/N) : ")

            if xac_nhan.upper() == "Y":
                tickets.remove(ticket)
                print("Xóa thành công")
            else:
                print("Đã hủy thao tác")

            return

    print("Không tìm thấy ticket")


def tim_kiem_ticket():
    if len(tickets) == 0:
        print("Danh sách ticket đang trống")
        return
    print("=== Tìm kiếm ===")
    print("1. Tìm theo mã ticket")
    print("2. Tìm theo tên khách hàng")
    print("3. thoát")

    lua_chon = input("Nhập lựa chọn : ")

    ket_qua = []

    if lua_chon == "1":
        ma = input("Nhập mã ticket muốn tìm : ")

        for ticket in tickets:
            if ticket["ma"].lower() == ma.lower():
                ket_qua.append(ticket)
    elif lua_chon == "2":
        ten = input("Nhập tên khách hàng muốn tìm : ")

        for ticket in tickets:
            if ten.lower() in ticket["Khách hàng"].lower():
                ket_qua.append(ticket)
    elif lua_chon == "3":
        return
    else:
        print("Lựa chọn không hợp lệ ")
        return

    if len(ket_qua) == 0:
        print("Không tìm thấy dữ liệu")
        return

    print("-" * 90)
    print(f"|{'Mã TK'}|{'Nội dung sự cố'}|{'Khách hàng'}|{'Cam kết'}|{'Thực tế'}|{'Chênh lệch'}|{'SLA'}|")
    for ticket in ket_qua:
        print(f"|{ticket['ma']}|{ticket['noi_dung']}|{ticket['khach_hang']}|{ticket['cam_ket']} phút |{ticket['thuc_te']} phút |{ticket['chenh_lech']} phút |{ticket['sla']}|")
    print("-" * 90)

def thong_ke_sla():
    if len(tickets) == 0:
        print("Danh sách đang trống")
        return

    hoan_hao = 0
    dat_chuan = 0
    canh_bao = 0
    nghiem_trong = 0

    for ticket in tickets:
        if ticket["sla"] == "Hoàn hảo":
            hoan_hao += 1
        elif ticket["sla"] == "Đạt chuẩn":
            dat_chuan += 1
        elif ticket["sla"] == "Cảnh báo":
            canh_bao += 1
        elif ticket["sla"] == "Nghiêm trọng":
            nghiem_trong += 1

    print("Thống kê chất lượng dịch vụ")
    print("Hoàn hảo:", hoan_hao)
    print("Đạt chuẩn:", dat_chuan)
    print("Cảnh báo:", canh_bao)
    print("Nghiêm trọng:", nghiem_trong)


while True:
    print("\n===== Quản Lý Về Hỗ Trợ =====")
    print("1. Hiển thị danh sách ticket")
    print("2. Tiếp nhận ticket mới")
    print("3. Cập nhật tiến độ xử lý")
    print("4. Xóa ticket khỏi hệ thống")
    print("5. Tìm kiếm yêu cầu hỗ trợ")
    print("6. Thống kê chất lượng dịch vụ")
    print("7. Thoát chương trình ")

    lua_chon = input("Nhập lựa chọn : ")
    match lua_chon :
        case "1":
            hien_thi_tickets()

        case "2":
            them_ticket()

        case "3":
            cap_nhat_ticket()

        case "4":
            xoa_ticket()

        case "5":
            tim_kiem_ticket()

        case "6":
            thong_ke_sla()

        case "7":
            print("Cảm mơn bạn đã sử dụng chương trình")
            break

        case _ :
            print("Lựa chọn không hợp lệ ")



