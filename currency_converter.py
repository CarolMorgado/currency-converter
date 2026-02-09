# Ask the amount
amount = float(input('Enter the amount: '))
# Insert the source currency
source_currency = input('Source currency (USD/EUR/CAD): ').upper()
# Insert the target currency
target_currency = input('Target currency (USD/EUR/CAD): ').upper()
# Calculate

currency = {'EUR/USD': 1.19,
            'USD/EUR': 0.84,
            'EUR/CAD': 1.62,
            'CAD/EUR': 0.62,
            'CAD/USD': 0.73,
            'USD/CAD': 1.36,
            }

key = f'{source_currency}/{target_currency}'

if key in currency:
    rate = currency[key]
    converted = amount * rate
    print(f'{amount:.2f} {source_currency} is equal to {converted:.2f} {target_currency}')
else:
    print(f'No rate found for {key}')
