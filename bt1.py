# python sẽ đọc từ trên xuống thì theo đề bài khi nhịp tim 135 thì nó sẽ chạy qua cái lớn hơn 100 đầu tiên nên sẽ xin ra 
# màu vàng và bỏ qua toàn bộ điều kiện còn lại và RED bị bỏ qua
# sửa code:
print("---- EMERGENCY TRIAGE SYSTEM ----")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
