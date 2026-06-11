""" 
    CHỨC NĂNG 1: NẠP TIỀN VÀO VÍ
        + Tạo hàm nạp tiền vào ví
        + Khởi tạo số tiền trong ví ban đầu = 0
        + tạo log
        + validate dữ liệu khi nhập số tiền âm
    CHỨC NĂNG 2: CHUYỂN TIỀN
        + tạo hàm chuyển tiền
            + cho người dùng nhập số tiền cần chuyển
            + validate dữ liệu:
                + nhập số điện thoại, yêu cầu 10 số
                + số tiền cần chuyển <= số dư trong ví
                + sau đó ghi log
"""
import logging
balance = 5000000

LOG_FILE = 'momo_log.log'

logging.basicConfig(
    filename= LOG_FILE,
    level= logging.INFO,
    format= '[%(asctime)s]-[%(levelname)s]-[%(message)s]'
)

def recharge_into_wallet(balance):
    try:
        recharge_balance = int(input("nhập số tiền vào ví: "))
        if recharge_balance <= 0:
            logging.error('lỗi số âm')
            print("số tiền nhập phải lớn hơn 0")
            return
        balance += recharge_balance
        
        logging.info(f'Deposit successful: {recharge_balance}. Current balance {balance}')
        print(f'nạp tiền thành công +{recharge_balance} VND')
        print(f'số dư hiện tại +{balance} VND')
    except ValueError as e:
        logging.error('lỗi dữ liệu')
        print("Lỗi", e)

def validate_sdt(phone_number):
    if len(phone_number) != 10 or not phone_number.startswith("0") or not phone_number.isdigit():
        return False
    return phone_number

def transfer_wallet():
    global balance
    phone_input = input("Nhập số điện thoại người nhập: ")
    if validate_sdt(phone_input):
        try:
            transfer_amount = int(input("nhập số tiền muốn chuyển: "))
            
            if transfer_amount < 0:
                logging.error(f'InvalidAmountError: Attempted to process {transfer_amount} VND.')
                print('số tiền không được âm')
                return
            if transfer_amount > balance:
                logging.error(f"InsufficientBalanceError: Attempted to transfer {transfer_amount} VND with balance {balance} VND.")
                print("số tiền chuyển không được lớn hơn số tiền trong ví")
                return
            if transfer_amount > 10000000:
                logging.warning(f'High value transaction detected: {transfer_amount} VND to {phone_input}')
                print('số tiền giao dịch lớn')
                balance -= transfer_amount
                return
            balance -= transfer_amount
            logging.info(f'Transfer successful: -{transfer_amount} VND to {phone_input}. Current Balance: {balance}')
        except ValueError as a:
            logging.error('lỗi dữ liệu')
            print('lỗi', a)
    else:
        print('số điện thoại không đúng định dạng')
        
def read_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
    
    try:
        with open(LOG_FILE, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
            if not lines:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                return
                
            last_5_logs = lines[-5:]
            for idx, log in enumerate(last_5_logs, 1):
                print(f"{idx}. {log.strip()}")
                
    except FileNotFoundError:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        
def check_balance():
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {balance:,} VND")
    logging.info(f"Balance checked. Current Balance: {balance}")
        
while True:
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví\n2. Chuyển tiền\n3. Xem lịch sử hệ thống\n4. Xem số dư tài khoản\n5. Thoát chương trình")
    
    choice = input('lựa chọn của bạn(1-5): ')
    
    match choice:
        case '1':
            recharge_into_wallet(balance)
        case '2':
            transfer_wallet()
        case '3':
            read_logs()
        case '4':
            check_balance()
        case '5':
            print('chương trình kết thúc')
            break
        case _:
            print('không hợp lệ. vui lòng nhập lại!')