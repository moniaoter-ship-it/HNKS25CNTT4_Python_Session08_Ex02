discount_codes=[]
description=""
shop_name=""

while True:
 print("\n===== MENU =====")
 print("1.Nhập dữ liệu sản phẩm")
 print("2.Chuẩn hóa tên shop")
 print("3.Kiểm tra mã giảm giá")
 print("4.Tìm kiếm thay thế")
 print("5.Thoát")

 choice=input("Nhập lựa chọn: ")

 if not choice.isdigit():
  print("Lựa chọn không hợp lệ")
  continue

 choice=int(choice)

 if choice==1:
  shop_name=input("Tên shop: ").strip()

  if shop_name=="":
   print("Tên shop không được bỏ trống")
   continue

  product=input("Tên sản phẩm: ").strip()
  description=input("Mô tả: ").strip()

  if description=="":
   print("Mô tả sản phẩm không được rỗng")
   continue

  category=input("Danh mục: ").strip().lower()

  keywords=input("Từ khóa: ").split(",")

  for i in range(len(keywords)):
   keywords[i]=keywords[i].strip()

  print("Tên shop:",shop_name)
  print("Tên sản phẩm:",product.title())
  print("Mô tả:",description)
  print("Độ dài:",len(description))
  print("Danh mục:",category)
  print("Từ khóa:",keywords)
  print("Số từ khóa:",len(keywords))
  print("Chữ thường:",description.lower())
  print("Chữ hoa:",description.upper())

 elif choice==2:
  old_shop=input("Nhập tên shop: ").strip()

  if old_shop=="":
   print("Tên shop không được bỏ trống")

  else:
   new_shop=old_shop.lower()
   new_shop=new_shop.replace(" ","-")

   if not new_shop.startswith("shop-"):
    new_shop="shop-"+new_shop

   print("Ban đầu:",old_shop)
   print("Chuẩn hóa:",new_shop)

 elif choice==3:
  code=input("Nhập mã giảm giá: ").strip()

  if code=="":
   print("Mã giảm giá rỗng")

  elif " " in code:
   print("Không được có khoảng trắng")

  elif len(code)<6 or len(code)>12:
   print("Độ dài 6-12 ký tự")

  elif code!=code.upper():
   print("Phải viết hoa")

  elif not code.isalnum():
   print("Chỉ gồm chữ và số")

  elif not code.startswith("SALE"):
   print("Phải bắt đầu bằng SALE")

  else:
   print("Mã giảm giá hợp lệ")
   discount_codes.append(code)
   print(discount_codes)

 elif choice==4:

  if description=="":
   print("Chưa có mô tả")
   continue

  find_word=input("Từ khóa tìm: ")
  replace_word=input("Từ khóa thay: ")

  if find_word in description:
   count=description.count(find_word)
   new_description=description.replace(find_word,replace_word)

   print("Số lần:",count)
   print("Mô tả mới:",new_description)

  else:
   print("Không tìm thấy từ khóa")

 elif choice==5:
  print("Thoát chương trình")
  break

 else:
  print("Lựa chọn không hợp lệ")