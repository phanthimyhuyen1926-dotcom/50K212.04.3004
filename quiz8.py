Câu 1: Lệnh nào trả về đường dẫn thư mục hiện tại mà chương trình Python đang chạy?
c. os.getcwd()
-os.path.dirname(): Trả về thư mục cha của đường dẫn được cung cấp, không phải thư mục hiện tại.
-os.listdir(): Liệt kê các tệp và thư mục trong thư mục hiện tại, không trả về đường dẫn.
Câu 2: Ký tự kết thúc dòng mặc định khi ghi file văn bản với write() là gì?
b. Không có; phải tự thêm nếu muốn xuống dòng
Câu 3: Làm thế nào để kiểm tra một đường dẫn là thư mục chứ không phải file?
a. os.path.isdir(path)
Câu 4: Hàm nào được sử dụng để mở một file trong Python?
a. open()
Câu 5: Phương thức nào trả về kích thước file hiện tại khi file đang mở ở chế độ ghi nhị phân?
c. file.tell() khi đã ghi hết dữ liệu
Câu 6: Thư viện làm việc với file Excel trong Python
Đáp án đúng: b. openpyxl
Câu 7: Hàm kiểm tra đường dẫn không tồn tại
Đáp án đúng: d. not os.path.exists(path)
Câu 8: Lệnh cần thiết sau khi ghi file
Đáp án đúng: c. file.close()
Câu 9 : Đảm bảo dữ liệu được lưu vào file
Đáp án đúng: a. file.close()
Câu 10: Lấy danh sách file và thư mục trong thư mục
Đáp án đúng: a. os.listdir(path)
Câu 11: Kết quả của file.read(10)
Đáp án đúng: c. Chuỗi gồm tối đa 10 ký tự (hoặc byte) từ file
Câu 12: Chức năng của open('test.txt', 'r+')
Đáp án đúng: c. Mở để vừa đọc vừa ghi, không xóa dữ liệu cũ
Câu 13: Gọi file.write("abc") khi file mở ở mode 'r'
Đáp án đúng: a. Gây lỗi vì file chỉ mở để đọc
Câu 14: Lệnh đổi tên file
Đáp án đúng: c. os.rename('old.txt', 'new.txt')
Câu 15: Kiểm tra thư mục làm việc hiện tại
Đáp án đúng: c. os.getcwd()
Câu 16: Lấy tên file từ đường dẫn
Đáp án đúng: a. os.path.basename(path)
Câu 17: Đọc file với for line in file:
Đáp án đúng: c. Mỗi lần lặp nhận một dòng dưới dạng chuỗi (bao gồm cả ký tự xuống dòng)
Câu 18: Ký tự phân cách thư mục trên Windows
Đáp án đúng: a. / (hoặc \ nhưng không có trong đáp án)
Câu 19: Chuyển đổi đối tượng Python thành chuỗi JSON
Đáp án đúng: c. json.dumps()
Câu 20: Ký tự kết thúc mỗi dòng khi đọc file bằng for line in f
Đáp án đúng: c. Thông thường vẫn giữ ký tự \n
Câu 21: Tạo thư mục mới kèm thư mục cha
Đáp án đúng: a. os.makedirs('duongdan/thu_muc_moi')
Câu 22: Tách phần mở rộng của file
Đáp án đúng: b. os.path.splitext('file.txt')
Câu 23: Ghi file văn bản có tiếng Việt
Đáp án đúng: c. Chỉ rõ encoding='utf-8' khi mở file
Câu 24: Trả về đường dẫn tuyệt đối từ đường dẫn tương đối
Đáp án đúng: c. os.path.abspath()
Câu 25: Trả về tên file cuối cùng của đường dẫn
Đáp án đúng: a. os.path.basename()
Câu 26: Kiểm tra file 'notes.txt' tồn tại
Đáp án đúng: d. os.path.exists('notes.txt')
Câu 27: Module làm việc với đường dẫn dạng object-oriented
Đáp án đúng: d. pathlib
Câu 28: Phương thức trả về vị trí con trỏ file
Đáp án đúng: a. tell()
Câu 29: Mode đọc file nhị phân
Đáp án đúng: c. 'rb'
Câu 30: Hàm nối thư mục thành đường dẫn an toàn
Đáp án đúng: c. os.path.join()


Câu 1: Xử lý đường dẫn đa nền tảng
Đáp án đúng: a. os.path.join('folder', 'file.txt')
Câu 2: Khác biệt write() và writelines()
Đáp án đúng: d. write() nhận 1 chuỗi, writelines() nhận list các chuỗi
Câu 3: Mở file với mode 'w' khi file đã tồn tại
Đáp án đúng: b. Nội dung cũ bị xóa, ghi mới hoàn toàn
Câu 4: Đảm bảo lưu file an toàn
Đáp án đúng: b. Gọi file.close() hoặc dùng with ... as ...
Câu 5: Mở file với mode 'x' khi file đã tồn tại
Đáp án đúng: d. Báo lỗi FileExistsError
Câu 6: Module làm việc với đường dẫn file
Đáp án đúng: b. os.path
Câu 7: Mode 'x' khi mở file
Đáp án đúng: d. Tạo file mới và báo lỗi nếu file đã tồn tại
Câu 8: Gọi close() nhiều lần trên cùng file
Đáp án đúng: d. Không có lỗi, đóng file và các lần gọi sau không có tác dụng gì thêm
Câu 9: Kiểm tra đường dẫn là file/thư mục
Đáp án đúng: c. os.path.isfile() và os.path.isdir()
Câu 10: Ghi file ở mode 'a' (append)
Đáp án đúng: a. Được thêm vào cuối file
Câu 11: Kiểm tra đường dẫn là thư mục
Đáp án đúng: b. os.path.isdir()
Câu 12: Trạng thái file sau khối with
Đáp án đúng: b. File đã được tự động đóng
Câu 13: Cách tốt nhất đảm bảo đóng file
Đáp án đúng: c. Sử dụng cấu trúc with open('file.txt') as file:
Câu 14: Duyệt cây thư mục
Đáp án đúng: d. os.walk()
Câu 15: Lấy phần mở rộng file
Đáp án đúng: a. os.path.splitext()
Câu 16: Đọc từng dòng trong file
Đáp án đúng: a. for line in f
Câu 17: Tạo thư mục mới
Đáp án đúng: b. os.makedirs()
Câu 18: Đặc điểm mode 'x'
Đáp án đúng: c. Dùng để tạo mới file, báo lỗi nếu file đã tồn tại
Câu 19: Lưu biến dạng key-value
Đáp án đúng: a. shelve
Câu 20: Ghi thêm dòng mới vào file
Đáp án đúng: b. file.write('dong moi\n')
Câu 21: Mode mở file để đọc
Đáp án đúng: a. 'r'
Câu 22: Tạo file mới (báo lỗi nếu tồn tại)
Đáp án đúng: c. open('filename','x')
Câu 23: Xóa file
Đáp án đúng: b. os.remove()
Câu 24: Đặc điểm mode 'w+'
Đáp án đúng: b. Có thể đọc và ghi, nếu file tồn tại sẽ bị xóa nội dung cũ
Câu 25: Kết quả của readlines()
Đáp án đúng: c. Một list, mỗi phần tử là một dòng trong file


Module nào dùng làm việc với đường dẫn file?
os.path
Hàm tách phần mở rộng file?
os.path.splitext()
Kiểm tra đường dẫn là thư mục?
os.path.isdir()
Tạo thư mục mới kèm thư mục cha?
os.makedirs()
Xóa file?
os.remove()	Hoặc os.unlink().
Mode chỉ đọc file?
'r'	Không sửa/xóa nội dung.
Mode tạo file mới (báo lỗi nếu tồn tại)?
'x'
Mode ghi đè nội dung cũ?
'w' hoặc 'w+'	'w+' cho phép đọc + ghi đè.
Mode ghi nối tiếp?
'a'	Giữ nguyên nội dung cũ, ghi thêm vào cuối.
Đặc điểm mode 'w+'?
Đọc + ghi, xóa nội dung cũ	Khác 'r+' (không xóa nội dung cũ).
Ghi thêm dòng mới?
file.write('text\n')	Thêm \n để xuống dòng.
Đọc từng dòng?
for line in file
Kết quả readlines()?
List các dòng (có \n)	Dùng splitlines() để bỏ \n.
Đảm bảo đóng file?
with open(...) as f:	Tự động đóng, kể cả khi có lỗi.
Kiểm tra file tồn tại?
os.path.exists()	Trả True/False.
Lưu biến dạng key-value?
shelve.
Duyệt cây thư mục?
os.walk()	Trả về đường dẫn, thư mục con, file.
Chuyển đổi object → JSON?
json.dumps()	Chuỗi JSON từ dict/list.
Gọi close() nhiều lần?
Không lỗi
File sau khi dùng with?
Tự động đóng




