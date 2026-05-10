Lista = ['Vanila', 'Greentea', 'Chocolate']
Listb = ['Ice cream', 'Teh', 'DairyMilk']

data_dict = dict(zip(Lista, Listb))

urutan = ['Chocolate', 'Vanila', 'Greentea']
hasil = {k: data_dict[k] for k in urutan}

print(hasil)
