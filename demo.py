"""Historical conditional yield demo. Run python demo.py from the project folder."""
from pathlib import Path
import tkinter as tk
from tkinter import ttk
import joblib
import pandas as pd

root = Path(__file__).resolve().parent / 'results'
bundle = joblib.load(root / 'pipeline.joblib')
data = pd.read_csv(root / 'clean.csv').query('Year > 2008')
data = data.loc[[pair in bundle['pairs'] for pair in zip(data.Area,data.Item)]]

def estimate(area, item, year, rain, pesticides, temp):
    if (area,item) not in bundle['pairs']:
        raise ValueError('Select a pair represented in training.')
    row = pd.DataFrame([dict(Area=area,Item=item,Year=year,Rain=rain,Pesticides=pesticides,Temp=temp)])
    actual = data[(data.Area==area)&(data.Item==item)&(data.Year==year)]
    if actual.empty: raise ValueError('Select a recorded year.')
    for key in ['Rain','Pesticides','Temp']:
        low,high = bundle['ranges'][key]
        if not low <= row.at[0,key] <= high and row.at[0,key]!=actual.iloc[0][key]:
            raise ValueError(f'{key} must be between {low:g} and {high:g}.')
    return bundle['model'].predict(row[bundle['features']])[0]/10000

def main():
    win = tk.Tk()
    win.title('Crop Yield Prediction | DS 602')
    panel = ttk.Frame(win,padding=24)
    panel.pack(fill='both',expand=True)
    ttk.Label(panel,text='Crop yield explorer',font=('Segoe UI',20,'bold'),foreground='#087f78').grid(row=0,columnspan=2,sticky='w')
    ttk.Label(panel,text='Historical scenarios   /   2009–2013   /   '+bundle['selected']).grid(row=1,columnspan=2,sticky='w',pady=8)
    boxes=[]
    for i,label in enumerate(['Country','Crop','Year','Rainfall (mm/year)','Pesticides (tonnes)','Temperature (°C)']):
        ttk.Label(panel,text=label).grid(row=i+2,column=0,sticky='w',pady=5)
        box = ttk.Combobox(panel,state='readonly',width=31) if i<3 else ttk.Entry(panel,width=34)
        box.grid(row=i+2,column=1,sticky='ew',padx=8)
        boxes.append(box)
    result=tk.StringVar()
    def calculate():
        try:
            value=estimate(boxes[0].get(),boxes[1].get(),int(boxes[2].get()),*[float(b.get()) for b in boxes[3:]])
            outside = [k for b,k in zip(boxes[3:],['Rain','Pesticides','Temp']) if not bundle['ranges'][k][0] <= float(b.get()) <= bundle['ranges'][k][1]]
            warning = ('\nOutside training range for '+', '.join(outside)) if outside else ''
            result.set(f'Estimated yield    {value:.2f} t/ha'+warning)
        except ValueError as exc:
            result.set(str(exc))
    def refresh(start):
        subset=data
        for i,col in enumerate(['Area','Item','Year']):
            if start<=i:
                boxes[i]['values']=sorted(subset[col].unique().tolist())
                boxes[i].current(0)
            subset=subset[subset[col].astype(str)==boxes[i].get()]
        row=subset.iloc[0]
        for box,key in zip(boxes[3:],['Rain','Pesticides','Temp']):
            box.delete(0,'end')
            box.insert(0,str(row[key]))
        observed.config(text=f'Recorded yield under original conditions    {row.Yield/10000:.2f} t/ha')
        calculate()
    for i,b in enumerate(boxes[:3]):
        b.bind('<<ComboboxSelected>>',lambda event,j=i: refresh(j+1))
    for b in boxes[3:]:
        b.bind('<KeyRelease>',lambda event:result.set('Recalculate to update the estimate.'))
    ttk.Button(panel,text='Estimate yield',command=calculate).grid(row=8,column=1,sticky='ew',pady=12)
    ttk.Button(panel,text='Restore inputs',command=lambda:refresh(3)).grid(row=8,column=0)
    ttk.Label(panel,textvariable=result,font=('Segoe UI',13,'bold'),wraplength=460).grid(row=9,columnspan=2,sticky='w')
    observed=ttk.Label(panel)
    observed.grid(row=10,columnspan=2,sticky='w',pady=6)
    ttk.Label(panel,text='Input changes illustrate model behaviour. They cannot establish causation.').grid(row=11,columnspan=2,sticky='w')
    refresh(0)
    win.mainloop()

if __name__=='__main__':
    main()
