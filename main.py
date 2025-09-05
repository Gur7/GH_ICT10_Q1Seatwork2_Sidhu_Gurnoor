from pyscript import display

restaurant_name = 'SIRB Hotgogs'
owner_name = 'Gurnoor Sidhu'
year_established = 2025
popular_item = 'Cheesy Hotdog Buns'
has_delivery = False
product_names = ['Hotdog', 'Hotdog Buns', 'Cheesy Hotdog Buns']
business_hours = '10 A.M. - 8 P.M.'
tax_rate = 0.07
common_allergens = ['beef, pork, wheat']

display(f"Restaurant name: {restaurant_name}", target="div1")
display(f"Owner: {owner_name}", target="div1")
display(f"Established: {year_established}", target="div1")
display(f"Popular Item: {popular_item}", target="div1")
display(f"Menu: {product_names}", target="div1")
display(f"Delivery Available: {"Yes" if has_delivery else "No"}", target="div1")
display(f"Business Hours: {business_hours}", target="div1")
display(f"Tax Rate: {tax_rate}", target="div1")
display(f"Common allergies: {common_allergens}", target="div1")