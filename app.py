# Danh sách để lưu các công việc
tasks = []

def add_task(task_name):
    """Thêm một công việc mới vào danh sách."""
    tasks.append(task_name)
    print(f"Đã thêm công việc: '{task_name}'")

def list_tasks():
    """Liệt kê tất cả công việc với số thứ tự"""
    if not tasks:
        print("Danh sách công việc đang trống.")
    else:
        print("Danh sách công việc hiện có:")
        for idx, t in enumerate(tasks, 1):
            print(f"{idx}. {t}")

# --- Điểm bắt đầu của chương trình ---
if __name__ == "__main__":
    print("Chào mừng đến với ứng dụng To-Do List!")
    add_task("Học bài Git và GitHub")
    add_task("Làm bài tập thực hành ở nhà")
    
    # Gọi hàm liệt kê tất cả công việc
    list_tasks()


