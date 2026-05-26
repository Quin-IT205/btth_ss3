while True:
    number = int(input('Nhập số lượng nhân viên: '));
    for i in range(1, number+1):
        print(f'\nNhân viên {i}');
        full_name = input('Tên nhân viên: ');
        number_days = int(input('Số ngày đi làm: '));
        print('Thông tin nhân viên:');
        print('Tên:', full_name);
        print('Số ngày đi làm: ', number_days);
        
        if number_days > 20:
            print('Nhân viên chuyên cần tốt\n');
        else:
            print('Cần cải thiện chuyên cần\n');

    conform = input('Tiếp tục chương trình? (y/n): ');
    if conform == 'n':
        print('Chương trình kết thúc');
        break;