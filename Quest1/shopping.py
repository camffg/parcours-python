def remember_the_milk(shopping_list):
    """
    Ensure 'milk' is in the shopping list unless the list is empty.

    Parameters:
    shopping_list (list of str): List of items to buy.

    Returns:
    list of str: Updated list with 'milk' added if necessary.
    """
    if not shopping_list:
        return shopping_list  # Return empty list as is

    if 'milk' not in shopping_list:
        shopping_list.append('milk')
    
    return shopping_list

def clean_list(shopping_list):
 """Cleans and formats a shopping list."""
cleaned_list = []

def clean_list(shopping_list):
    if not shopping_list:
        return []

    cleaned_items = [item.strip() for item in shopping_list]
    lower_items = [s.lower() for s in cleaned_items]

    if "milk" not in lower_items:
        cleaned_items.append("milk")

    final_list = []
    for i, item in enumerate(cleaned_items, start=1):
        item = item.strip().capitalize()
        final_list.append(f"{i}/ {item}")

    return final_list


