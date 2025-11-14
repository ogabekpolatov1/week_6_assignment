def calculate_product_revenue(product_tuple):
    price = product_tuple[2]   
    sold = product_tuple[3]    
    return price * sold

def find_top_revenue_product(products):
    highest_revenue = -1
    best_product = ""
    for product in products:
        product_id = product[0]
        revenue = calculate_product_revenue(product)
        if revenue > highest_revenue:
            highest_revenue = revenue
            best_product = product_id
        elif revenue == highest_revenue:
            if product_id < best_product:
                best_product = product_id
    return best_product

def get_products_in_category(products, category_name):
    category_products = []
    for product in products:
        product_id = product[0]
        category = product[1]
        if category == category_name:
            category_products.append(product_id)
    category_products.sort()
    return category_products

def get_category_sales_summary(products):
    category_totals = {}
    
    
    for product in products:
        category = product[1]
        units_sold = product[3]
        if category in category_totals:
            category_totals[category] += units_sold
        else:
            category_totals[category] = units_sold

    
    summary = [(category, total) for category, total in category_totals.items()]
    
    
    summary.sort()
    return summary

def analyze_products(products):
    top_revenue_product_id = find_top_revenue_product(products)
    electronics_product_ids = get_products_in_category(products, 'Electronics')
    category_summary = get_category_sales_summary(products)
    
    return (top_revenue_product_id, electronics_product_ids, category_summary)

products = [
    ('P101', 'Electronics', 799.99, 150),
    ('P205', 'Books', 24.50, 500),
    ('P102', 'Electronics', 499.50, 200),
    ('P301', 'Home Goods', 120.00, 800),
    ('P206', 'Books', 19.99, 650)
]

print(analyze_products(products))