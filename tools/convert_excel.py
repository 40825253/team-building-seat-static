#!/usr/bin/env python3
"""Offline Excel/CSV to static JSON; requires openpyxl for XLSX."""
import csv,json,sys,argparse
from pathlib import Path

def convert(source):
    if source.suffix.lower()=='.xlsx':
        from openpyxl import load_workbook
        wb=load_workbook(source,read_only=True,data_only=True)
        try: rows=iter(wb.active.iter_rows(values_only=True)); data=read_rows(rows)
        finally: wb.close()
    elif source.suffix.lower()=='.csv':
        with source.open(encoding='utf-8-sig',newline='') as f: data=read_rows(csv.reader(f))
    else: raise ValueError('只支援 .xlsx 或 UTF-8 CSV')
    return {'version':1,'guests':data}

def read_rows(rows):
    header=next(rows,None)
    if not header: raise ValueError('空白檔案')
    cols=[str(x or '').strip().lower() for x in header]
    idx=[]
    for aliases in [('姓名','name'),('桌號','seat','table','table_no')]:
        pos=next((i for i,v in enumerate(cols) if v in aliases),None)
        if pos is None: raise ValueError('第一列必須包含「姓名」與「桌號」')
        idx.append(pos)
    output=[]; seen=set()
    for line,row in enumerate(rows,2):
        if not row or all(v is None or not str(v).strip() for v in row):continue
        values=[str(row[i]).strip() if i<len(row) and row[i] is not None else '' for i in idx]
        if any(not v or len(v)>80 for v in values):raise ValueError(f'第 {line} 列姓名或桌號空白／超過80字')
        name,seat=values
        key=name.casefold()
        if key in seen:raise ValueError(f'第 {line} 列姓名重複：{name}')
        seen.add(key);output.append({'name':name,'seat':seat})
        if len(output)>10000:raise ValueError('最多10000筆')
    if not output:raise ValueError('沒有有效名單')
    return output

if __name__=='__main__':
    p=argparse.ArgumentParser(description='在本機將 Excel 轉為 GitHub Pages 靜態名單')
    p.add_argument('source',type=Path,help='Excel .xlsx 或 CSV .csv')
    p.add_argument('-o','--output',type=Path,default=Path(__file__).resolve().parents[1]/'data'/'seats.json')
    a=p.parse_args()
    try:
        if a.source.stat().st_size>5*1024*1024:raise ValueError('檔案不可超過5MB')
        data=convert(a.source)
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(f'已輸出 {len(data["guests"])} 筆至 {a.output}')
    except (OSError,ValueError,ImportError) as e:
        print(f'轉換失敗：{e}',file=sys.stderr);sys.exit(1)
