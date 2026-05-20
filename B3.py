num_invoices = int(input("Nhap so luong hoa don trong ca: "))

if num_invoices > 0:
    first_invoice = int(input("Nhap gia tri hoa don thu 1: "))
    max_invoice = first_invoice
    min_invoice = first_invoice

    for i in range(2, num_invoices + 1):
        current_invoice = int(input(f"Nhap gia tri hoa don thu {i}: "))
        if current_invoice > max_invoice:
            max_invoice = current_invoice
        if current_invoice < min_invoice:
            min_invoice = current_invoice

    print("--- KET QUA KIEM TOAN CA RIKKEI STORE ---")
    print(f"Hoa don co gia tri cao nhat: {max_invoice} VND")
    print(f"Hoa don co gia tri thap nhat: {min_invoice} VND")