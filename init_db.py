import sqlite3

conn = sqlite3.connect("news.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS news (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    image TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# Xóa dữ liệu cũ
cursor.execute("DELETE FROM news")

# Dữ liệu mẫu (tiêu đề, nội dung dài, ảnh theo chủ đề)
sample_news = [
    (
        "AI bùng nổ toàn cầu",
        """Trí tuệ nhân tạo (AI) đang trở thành trung tâm của làn sóng công nghệ mới.
        Các tập đoàn lớn như Google, Microsoft, OpenAI liên tục ra mắt sản phẩm và nền tảng AI tiên tiến.
        Ứng dụng của AI trải dài từ y tế (chuẩn đoán bệnh), giáo dục (trợ giảng ảo) đến tài chính (phân tích thị trường).
        Các chuyên gia dự đoán rằng AI sẽ góp phần tạo nên cuộc cách mạng công nghiệp lần thứ 5 trong vài năm tới.""",
        "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?ixlib=rb-4.0.3&auto=format&fit=crop&w=1400&q=80"
    ),
    (
        "Công nghệ 4.0 và chuyển đổi số",
        """Kỷ nguyên công nghệ 4.0 đã và đang tác động sâu sắc đến đời sống xã hội.
        Internet vạn vật (IoT) kết nối hàng triệu thiết bị thông minh, dữ liệu lớn (Big Data) hỗ trợ ra quyết định,
        còn Blockchain đang thay đổi ngành tài chính. Doanh nghiệp Việt Nam cũng bắt đầu đẩy mạnh chuyển đổi số
        nhằm tăng năng suất và giảm chi phí vận hành.""",
        "https://images.unsplash.com/photo-1581091870627-3c7c9c9c0f42?ixlib=rb-4.0.3&auto=format&fit=crop&w=1400&q=80"
    ),
    (
        "Bóng đá Việt Nam thăng hoa",
        """Đội tuyển Việt Nam tiếp tục chứng minh sức mạnh tại khu vực Đông Nam Á khi giành chiến thắng 3-0 trước Thái Lan.
        Với lối chơi tấn công đẹp mắt và sự tỏa sáng của các cầu thủ trẻ,
        đội tuyển đang nhận được nhiều kỳ vọng từ người hâm mộ cho chiến dịch vòng loại World Cup sắp tới.""",
        "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?ixlib=rb-4.0.3&auto=format&fit=crop&w=1400&q=80"
    ),
    (
        "Kinh tế toàn cầu phục hồi",
        """Sau đại dịch COVID-19, nhiều quốc gia đang nỗ lực tái thiết nền kinh tế.
        Mỹ và châu Âu tung ra các gói kích thích lớn, trong khi châu Á trở thành động lực tăng trưởng mới.
        Tuy nhiên, lạm phát, biến động địa chính trị và khủng hoảng năng lượng vẫn là những rủi ro lớn cho triển vọng phục hồi.""",
        "https://images.unsplash.com/photo-1521540216272-a50305cd4421?ixlib=rb-4.0.3&auto=format&fit=crop&w=1400&q=80"
    )
]

cursor.executemany("INSERT INTO news (title, content, image) VALUES (?, ?, ?)", sample_news)

conn.commit()
conn.close()
print("✅ Đã thêm dữ liệu mẫu chi tiết vào database!")
