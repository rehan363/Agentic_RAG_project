import re 

with open('visionaimind_scrape.md', 'r') as md_file:
    content = md_file.read()

plain_text = re.sub(r'!\[.*?\]\(.*?\)', '', content)
plain_text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', plain_text)  # Remove links, keep text
plain_text = re.sub(r'[#>*`~_\-\[\]]', '', plain_text)  # Remove markdown symbols
plain_text = re.sub(r'\n{2,}', '\n\n', plain_text)  # Normalize multiple newlines

with open('visionaimind_scrape.txt', 'w') as txt_file:
    txt_file.write(plain_text.strip())