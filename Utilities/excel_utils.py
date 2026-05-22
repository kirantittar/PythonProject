import openpyxl

def get_excel_data(file, sheet):
    wb = openpyxl.load_workbook(file)
    sh = wb[sheet]

    data = []  #here converting excel data into list.

    for i in range(2, sh.max_row + 1):
        row = []
        for j in range(1, sh.max_column + 1):
            row.append(sh.cell(i, j).value)
        data.append(row)

    return data