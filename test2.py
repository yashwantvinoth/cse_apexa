
course = "May_18_2024"
course = course.split('_')
print(course)


def str_to_key_value(text):

  if not text:
    return {}  # Handle empty string case
  key, value = text.split(":", 1)  # Split at most once on ':'
  return {key.strip(): value.strip()}  # Remove leading/trailing whitespace

# Example usage
text ='{"AP Calculus AB":"May_19_2024"}'
key_value_dict = str_to_key_value(text)
print(key_value_dict)


for key in key_value_dict:
  print(key, key_value_dict[key])  # Access the key
  

  