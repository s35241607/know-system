"""
簡單的偵錯測試腳本
用於測試 VS Code 偵錯功能是否正常
"""

def main():
    print("🐛 偵錯測試開始...")
    
    # 設定一個中斷點在這裡
    message = "Hello, Debug World!"
    print(f"📝 訊息: {message}")
    
    # 測試變數
    numbers = [1, 2, 3, 4, 5]
    total = sum(numbers)
    
    print(f"🔢 數字列表: {numbers}")
    print(f"➕ 總和: {total}")
    
    # 測試字典
    config = {
        "app_name": "議題追蹤系統",
        "version": "1.0.0",
        "debug": True
    }
    
    print(f"⚙️ 配置: {config}")
    
    # 測試迴圈
    for i, num in enumerate(numbers):
        result = num * 2
        print(f"🔄 第 {i+1} 次迴圈: {num} * 2 = {result}")
    
    print("✅ 偵錯測試完成!")

if __name__ == "__main__":
    main()