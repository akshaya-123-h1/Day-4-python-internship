#clean-up task
text = " python-developer "
clean_text = text.strip()
clean_text = clean_text.replace("-", " ")
clean_text = clean_text.title()
print(clean_text)
