import re
import pandas as pd
import phonenumbers
from phonenumbers import NumberParseException

# ===================== Read File =====================

with open(r'2026_02_contact-extractor\inputs\messages_raw.txt', encoding='utf-8') as f:
    text = f.read()

# ===================== Patterns =====================

email_pattern = r'[\w\.-]+@[\w\.-]+\.\w+'
phone_pattern = r'\+\d{1,3}[\s-]?\d{1,3}[\s-]?\d{3,4}[\s-]?\d{4}|\b0\d{9,10}\b|\b1\d{9}\b'
link_pattern  = r'https?:\/\/(?:www\.)?[^\s,;!]+|www\.[^\s,;!]+'

# ===================== Extract Emails =====================

emails = re.findall(email_pattern, text)
emails = list(set(e.strip() for e in emails))
emails.sort()

# ===================== Extract Phones =====================

raw_phones = re.findall(phone_pattern, text)
clean_phones = []

for num in raw_phones:
    num = num.strip()
    try:
        parsed    = phonenumbers.parse(num, None)
        formatted = phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
        clean_phones.append(formatted)
    except NumberParseException:
        if num:
            clean_phones.append(num)

clean_phones = list(set(clean_phones))
clean_phones.sort()

# ===================== Extract Links =====================

links = re.findall(link_pattern, text)
links = list(set(l.strip().rstrip('.,;!') for l in links))
links.sort()

# ===================== Save to Excel =====================

output_path = r'2026_02_contact-extractor\outputs\extracted_contacts.xlsx'

with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
    pd.DataFrame(emails,       columns=['Email']).to_excel(writer, sheet_name='Emails', index=False)
    pd.DataFrame(clean_phones, columns=['Phone']).to_excel(writer, sheet_name='Phones', index=False)
    pd.DataFrame(links,        columns=['Link'] ).to_excel(writer, sheet_name='Links',  index=False)

# ===================== Summary =====================

print(f'{"  Extraction Summary  ":=^40}')
print(f"Emails : {len(emails)}")
print(f"Phones : {len(clean_phones)}")
print(f"Links  : {len(links)}")
print(f"Saved  : {output_path}")
print("=" * 40)