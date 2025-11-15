def print_swift_info(swift_code):
    bank_code = swift_code[:4]  
    country_code = swift_code[4:6]  
    print(f'Bank Code: {bank_code}')
    print(f'Country Code: {country_code}')

swift = input('Podaj kod SWIFT: ')

print_swift_info(swift)

print("\nInformacje o kodach SWIFT:")
print_swift_info('BPKOPLPW')  
print_swift_info('CHASUS33')  
print_swift_info('DEUTDEFF')  
