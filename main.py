#Câu1 : Tạo 1 lớp Student có các thuộc tính như mã sinh viên , họ tên , điểm GPA,..
# Viết chương trình chính có menu như bên dưới .
# 1. Thêm sinh viên 
# 2. In ra danh sách sinh viên mới 
# 3. Tìm kiếm sinh viên theo mã 
# 4. In ra top 3 sinh viên có điểm GPA cao nhất 
# 5. Thoát 

from student  import Student


def add_student(ls_student):
    print("\n==============================================")
    print(" ======== CHỨC NĂNG 1: NHẬP THÊM SINH VIÊN ========")
    print("==============================================")
    

    while True:
        id_student = input("Nhập mã sinh viên: ").strip()
        if id_student == '':
            print(" Mã sinh viên không được để trống!")
        else:
            break
            

    while True:
        full_name = input("Nhập họ và tên của sinh viên: ").strip()
        if full_name == '':
            print(" Họ và tên của sinh viên không được để trống!")
        else:
            break
            

    while True:
        try:
          
            score_gpa = float(input("Nhập điểm GPA của sinh viên: "))
            if score_gpa < 0:
                print(" Điểm không hợp lệ. Vui lòng nhập điểm lớn hơn hoặc bằng 0!")
            else:
                break
        except ValueError:
            print("  Vui lòng nhập điểm dưới dạng số!")
            
  
    new_student = Student(id_student, full_name, score_gpa)
    ls_student.append(new_student)
    print("\n=> Đã thêm sinh viên vào hệ thống!")
    

def show_students(ls_student):
    print ("\n ==== DANH SÁCH SINH VIÊN =====")
    if not ls_student:
        print ("Hiện tại chưa có sinh viện trong hệ thống !")
        return 
    for student in ls_student:
        print(student)
        
        
def search_input(ls_student):
    print ("\n === TÌM KIẾM SINH VIÊN ======")
    if not ls_student:
        print ("Hệ thống chưa có dữ liệu sinh viên")
        return 
    search_id = input("Nhập mã sinh viên cần tìm :").strip()
    found = False
    for student in ls_student:
        if student.id_student ==search_id:
            print ("=>Thông tin sinh viên tìm thấy!")
            print (student)
            found = True
            break
     
    if not found:
       print (f"=>Không tìm thấy sinh viên nào mang theo mã '{search_id}'. ")


def show_top_3_student(ls_student):
        print ("\n=== TOP 3 DANH SÁCH SINH VIÊN CÓ GPA CAO NHẤT =====")
        if not ls_student:
            print ('Hệ thống chưa tìm thấy sinh nào hết!')
            return 
        sorted_student = sorted(ls_student,key=lambda s: s.score_gpa,reverse=True)
        top_3 = sorted_student[:3]
        for i ,student in enumerate(top_3):
            print (f"Top{i+1}:{student}")
# Chức năng 5 : Cập nhật thông tin của sinh viên 
def update_student(ls_student):
    print("\n === CẬP NHẬT THÔNG TIN SINH VIÊN ======")
    if not ls_student:
        print("Hệ thống chưa có dữ liệu sinh viên!")
        return 
        
    search_id = input("Nhập mã sinh viên cần cập nhật: ").strip()
    
    for student in ls_student:
        if student.id_student == search_id:
            while True:
                print(f"\n=> Đang cập nhật cho sinh viên: {student.full_name} (Mã: {student.id_student})")
                print("1. Cập nhật mã sinh viên")
                print("2. Cập nhật họ tên")
                print("3. Cập nhật điểm GPA")
                print("4. Hoàn tất và Thoát")
                
                choice = input("Mời bạn chọn thao tác (1-4): ").strip()
                
                if choice == '1':
                    new_id = input("Nhập mã sinh viên mới: ").strip()
                    if new_id != '':
                        student.id_student = new_id
                        print("-> [Thành công] Đã cập nhật mã sinh viên!")
                    else:
                        print("-> Mã không được để trống!")
                        
                elif choice == '2':
                    new_name = input("Nhập họ tên mới: ").strip()
                    if new_name != '':
                        student.full_name = new_name
                        print("-> [Thành công] Đã cập nhật họ tên!")
                    else:
                        print("-> Tên không được để trống!")
                        
                elif choice == '3':
                    try:
                        new_gpa = float(input("Nhập điểm GPA mới: "))
                        if new_gpa >= 0:
                            student.score_gpa = new_gpa
                            print("-> [Thành công] Đã cập nhật điểm GPA!")
                        else:
                            print("-> Điểm không hợp lệ (Phải >= 0)!")
                    except ValueError:
                        print("-> Vui lòng nhập điểm dưới dạng số!")
                        
                elif choice == '4':
                    print("=> Đã hoàn tất quá trình cập nhật!")
                    return 
                else:
                    print("-> Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4!")
            return 
            

    print(f"=> [Lỗi] Không tìm thấy sinh viên nào mang mã '{search_id}'.")
            
                
                                
        
 
 
def  main ():
    ls_student = list()
    while True :
     print (" ====HỆ THỐNG QUẢN LÝ SINH VIÊN =========")
     print ("1.Thêm sinh viên ")
     print ("2.In ra danh sách sinh viên")
     print ("3.Tìm kiếm sinh viên theo mã")
     print ("4.In ra top 3 sinh viên có điểm GPA cao nhất")
     print ("5.Cập nhật thông tin sinh viên ")
    #  print ("6.Xóa thông tin sinh viên ")
     print ("7.Thoát chương trình")
     choice = input("Nhập lựa chọn chức năng từ (1-5):").strip()
     
     if choice =='1':
         add_student(ls_student)
     elif choice =='2':
         show_students(ls_student)
     elif choice =='3':
         search_input(ls_student)
     elif choice =='4':
         show_top_3_student(ls_student)
     elif choice =='5':
         update_student(ls_student)
     elif choice =='5':
        print ("Kết thúc chương trình ")
        return 
     else:
        print ("Lựa chọn của bạn không hợp lệ . Vui lòng thực hiện lại đúng với thao tác nhé")
        


if __name__ =="__main__":
    main()
    
