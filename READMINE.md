Báo cáo phân tích bài toán:
INPUT: 
class CreateInventories(BaseModel):
    id : int
    warehouse_code: str
    location: str

OUTPUT:
- Trước khi thêm dữ liệu vào mysql tạo một biên existing_inventory và query phiên đăng nhập db: Session . 
Dùng filter để có thể check ClassModel ở phần models tức là dữ liệu với warehouse_code có trùng vói warehose_code có trong mysql hay không nếu có raise lỗi 400 cho api
Còn nếu không thì add() để có thể thêm dữ liệu chính thức vào mySQL

*Note: Để ngăn chặn nếu người dùng nhấn 2 lần tiên tiếp cùng 1 kiểu thêm thì mình sử dụng khối try - except với IntergrityError được import từ sqlalchemy.exc để có thể bắt lỗi ngắn crash chương trình

