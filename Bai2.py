import json

with open('data.txt', 'w', encoding='utf-8') as file:
    file.write("Dòng 1: Python là ngôn ngữ lập trình mạnh mẽ\n")
    file.write("Dòng 2: Xử lý file là kỹ năng quan trọng\n")
    file.write("Dòng 3: JSON giúp trao đổi dữ liệu dễ dàng\n")
    file.write("Dòng 4: Context manager giúp quản lý tài nguyên\n")
    file.write("Dòng 5: Bài tập này giúp thực hành file và JSON\n")

with open('data.txt', 'r', encoding='utf-8') as file:
    for line in file:
        print(line.strip())

student_info = {
    "name": "An",
    "age": 20,
    "scores": [8, 9, 7]
}

with open('student.json', 'w', encoding='utf-8') as json_file:
    json.dump(student_info, json_file, ensure_ascii=False, indent=2)

with open('student.json', 'r', encoding='utf-8') as json_file:
    loaded_data = json.load(json_file)
    print("JSON đọc từ file:", loaded_data)

print(f"Tên: {loaded_data['name']}")
print(f"Tuổi: {loaded_data['age']}")
print(f"Điểm: {loaded_data['scores']}")
