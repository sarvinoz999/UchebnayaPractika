import pandas

excel_path = r"res.xlsx"

for sheet_name, df in pandas.read_excel(excel_path, sheet_name=None).items():
    df.to_csv(f"csv/{sheet_name}.csv", index=False, encoding='utf-8-sig')