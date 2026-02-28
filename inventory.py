import sqlite3

# إنشاء الاتصال بقاعدة البيانات
conn = sqlite3.connect('inventory.db')
cursor = conn.cursor()

# إنشاء الجدول إذا لم يكن موجوداً
cursor.execute('''CREATE TABLE IF NOT EXISTS products 
                  (id INTEGER PRIMARY KEY, name TEXT, quantity INTEGER, price REAL)''')
conn.commit()

def add_product():
    name = input("اسم المنتج: ")
    qty = int(input("الكمية: "))
    price = float(input("السعر: "))
    cursor.execute("INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)", (name, qty, price))
    conn.commit()
    print("✅ تم إضافة المنتج بنجاح!")

def view_products():
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    print("\n--- قائمة المخزن ---")
    for row in rows:
        print(f"ID: {row[0]} | المنتج: {row[1]} | الكمية: {row[2]} | السعر: {row[3]}€")

def main():
    while True:
        print("\n1. إضافة منتج | 2. عرض المخزن | 3. خروج")
        choice = input("اختر عملية: ")
        if choice == '1': add_product()
        elif choice == '2': view_products()
        elif choice == '3': break
    conn.close()

if __name__ == "__main__":
    main()


