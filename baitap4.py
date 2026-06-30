# Phần 1: Báo cáo phân tích
# 1. Input của bài toán

# API:

# GET /products

# API nhận 2 Query Parameters:

# Query Parameter	Kiểu dữ liệu	Bắt buộc	Ý nghĩa
# keyword	str	Không	Tìm sản phẩm theo tên
# max_price	float	Không	Lọc sản phẩm có giá nhỏ hơn hoặc bằng giá này

# Ví dụ:

# GET /products
# GET /products?keyword=mouse
# GET /products?max_price=1000000
# GET /products?keyword=mouse&max_price=300000
# 2. Output mong muốn

# API trả về danh sách sản phẩm phù hợp với điều kiện tìm kiếm.

# Nếu không truyền Query Parameter nào → trả về toàn bộ sản phẩm.
# Nếu truyền keyword → trả về các sản phẩm có tên chứa từ khóa (không phân biệt chữ hoa, chữ thường).
# Nếu truyền max_price → trả về các sản phẩm có giá nhỏ hơn hoặc bằng max_price.
# Nếu truyền cả keyword và max_price → trả về các sản phẩm thỏa mãn đồng thời cả hai điều kiện.
# Nếu max_price < 0 → trả về:
# {
#     "detail": "max_price không được âm"
# }
# 3. Đề xuất giải pháp xử lý bài toán
# Khai báo API GET /products.
# Khai báo hai Query Parameters:
# keyword: str = None
# max_price: float = None
# Kiểm tra giá trị của max_price.
# Nếu nhỏ hơn 0 thì trả về thông báo lỗi.
# Duyệt qua danh sách products.
# Kiểm tra từng sản phẩm:
# Nếu có keyword thì kiểm tra tên sản phẩm có chứa từ khóa hay không (không phân biệt hoa, thường).
# Nếu có max_price thì kiểm tra giá sản phẩm có nhỏ hơn hoặc bằng max_price hay không.
# Nếu sản phẩm thỏa mãn các điều kiện thì thêm vào danh sách kết quả.
# Trả về danh sách kết quả.
# 4. Thiết kế các bước xử lý bài toán
# Khởi tạo ứng dụng FastAPI.
# Khai báo danh sách products.
# Tạo API GET /products.
# Nhận keyword và max_price từ Query Parameters.
# Kiểm tra max_price.
# Nếu nhỏ hơn 0 thì trả về lỗi.
# Tạo danh sách kết quả rỗng.
# Duyệt từng sản phẩm trong products.
# Kiểm tra điều kiện theo keyword.
# Kiểm tra điều kiện theo max_price.
# Nếu thỏa mãn thì thêm sản phẩm vào danh sách kết quả.
# Trả về danh sách kết quả.

from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]


@app.get("/products")
def get_products(keyword: str = None, max_price: float = None):

    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )

    result = []

    for product in products:
        # Kiểm tra keyword
        if keyword is not None:
            if keyword.lower() not in product["name"].lower():
                continue

        # Kiểm tra max_price
        if max_price is not None:
            if product["price"] > max_price:
                continue

        result.append(product)

    return result