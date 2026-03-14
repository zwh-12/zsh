def get_temp():
    while True:
        try:
            return float(input("请输入温度："))  # 获取数字输入
        except ValueError:
            print("请输入有效数字！")  # 非数字提示

def convert(temp, unit):
    if unit == 'C': return temp * 9/5 + 32  # 摄氏转华氏
    if unit == 'F': return (temp - 32) * 5/9  # 华氏转摄氏
    return "单位无效(C/F)"

if __name__ == "__main__":
    t = get_temp()
    u = input("请输入单位(C=摄氏,F=华氏)：").upper().strip()
    print(f"转换结果：{convert(t, u)}")
