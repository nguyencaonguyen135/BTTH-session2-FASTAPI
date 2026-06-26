from fastapi import FastAPI, HTTPException, status

app = FastAPI(
    title="Course Management API",
    description="Mini API quản lý danh sách khóa học của trung tâm đào tạo",
    version="1.0.0"
)

# 1. Danh sách dữ liệu mẫu (Lưu tạm trong Memory List)
courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    },
    {
        "id": 3,
        "code": "RE201",
        "name": "Web Development with React",
        "level": "intermediate",
        "price": 2500000
    }
]


@app.get("/health", tags=["System"])
def health_check():
    """API dùng để kiểm tra trạng thái hoạt động của hệ thống."""
    return {"message": "API is running"}


@app.get("/courses", tags=["Courses"])
def get_all_courses():
    """API trả về toàn bộ danh sách khóa học hiện có."""
    return courses


@app.get("/courses/{course_id}", tags=["Courses"])
def get_course_detail(course_id: int):
    # Ràng buộc: Nếu course_id <= 0, trả về lỗi Bad Request phù hợp
    if course_id <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="ID khóa học không hợp lệ. ID phải lớn hơn 0."
        )
    
    # Tìm kiếm khóa học trong danh sách dựa vào ID
    for course in courses:
        if course["id"] == course_id:
            return course
            
    # Ràng buộc: Nếu duyệt hết danh sách mà không thấy, trả về lỗi 404 Not Found
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Không tìm thấy khóa học nào có ID bằng {course_id}."
    )