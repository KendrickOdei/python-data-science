import pandas as pd

myData = {
    "product": ['Mouse', 'Keyboard', 'Headset', 'Monitor', 'Webcam', 'Mic'],
    "category": ['Peripherals', 'Peripherals', 'Audio', 'Display', 'Peripherals', 'Audio'],
    "price": [120, 200, 250, 500, 80, 150],
    "Quantity": [12, 20, 10, 5, 15, 8]
}

df = pd.DataFrame(myData)
# Create a new column 'Total_Value'
df['Total_Value'] = df['price'] * df['Quantity']



total_audio_qty = df.groupby('category')['Quantity'].sum()
print(total_audio_qty['Audio'])

max_price = df.groupby('category')['price'].max()
print(max_price)
