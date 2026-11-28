#paso 1
email = 'alice.johnson@company.com'
#paso 2
print(f'Email: {email}')
#paso 3
at_position = email.find('@')
print(f'Position of @: {at_position}')
#paso 4
username = email[:at_position]
print(f'Username: {username}')
#paso 5
has_at = '@' in email
print(f'Has @ symbol: {has_at}')
#paso 6
has_com = '.com' in email
print(f'Has .com: {has_com}')
#paso 7
messy_name = '  sARaH dAVis  '
#paso 8
print(f'Original name: \'{messy_name}\'')
#paso 9
clean_name = messy_name.title()
#paso 10
clean_name = messy_name.strip().title()
print(f'Cleaned name: \'{clean_name}\'')
#paso 11
messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email= messy_email.strip().lower()
print(f'Original email: \'{messy_email}\'\nCleaned email: \'{clean_email}\'')
#paso 12
name_badge = clean_name.upper()
print(f'Name badge: {name_badge}')
#paso 13
at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]
print(f'Email: {clean_email}')
print(f'Username: {email_user}')
#paso 14
display_name = email_user.replace('.',' ').title()
print(f'Display name: {display_name}')
#paso 15
phone = '123-456-7890'
phone_clean = phone.replace('-','')
print(f'Phone with dashes: {phone_clean}')
print(f'Phone without dashes: {phone_clean}')
#paso 16
full_address = '123 Main Street, Springfield, IL'
addres_parts = full_address.split(', ')
print(f'Address parts: {addres_parts}')
#paso 17
rejoined = ' | '.join(addres_parts)
print(f'Rejoined: {rejoined}')
#paso 18
employee_code = 'EMP-2024-SD'
starts_with_emp = employee_code.startswith('EMP')
#paso 19
ends_with_com = clean_email.endswith('.com')
#paso 20
print(f'Code: {employee_code}')
print(f'Starts with EMP: {starts_with_emp}')
print(f'Clean Email: {clean_email}')
print(f'Ends with .com: {ends_with_com}')
#paso 21
dot_count = clean_email.count('.')
dash_count = employee_code.count('-')
#paso 22
print(f'Dots in email: {dot_count}')
print(f'Dashes in code: {dash_count}')

