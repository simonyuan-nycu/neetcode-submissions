class DynamicArray:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        # 初始化一個固定大小的陣列來模擬底層記憶體配置
        self.arr = [0] * capacity

    def get(self, i: int) -> int:
        return self.arr[i]

    def set(self, i: int, n: int) -> None:
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        # 如果當前元素數量已經達到容量上限，先進行擴充
        if self.size == self.capacity:
            self.resize()
        
        # 將新元素放在 size 的位置，並將 size 加 1
        self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        # 不需要真的刪除元素，只要把 size 往前移一格，
        # 下次 pushback 自然會把舊資料覆蓋掉，同時回傳彈出的值
        self.size -= 1
        return self.arr[self.size]

    def resize(self) -> None:
        # 容量翻倍
        self.capacity *= 2
        # 建立一個兩倍大的新陣列
        new_arr = [0] * self.capacity
        # 把舊陣列的元素一一搬遷過去
        for i in range(self.size):
            new_arr[i] = self.arr[i]
        # 更新底層陣列指向新陣列
        self.arr = new_arr

    def getSize(self) -> int:
        return self.size

    def getCapacity(self) -> int:
        return self.capacity