class ListNode:
    # 這是用來代表單一個「節點」的輔助類別
    def __init__(self, val=0, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    def __init__(self):
        # 使用一個「假頭（Dummy Node）」來避免處理頭節點為空的各種麻煩邊界條件
        self.dummy = ListNode() 
        # 維護一個尾巴指標，這樣 insertTail 就可以瞬間完成 O(1)，不用每次都從頭找
        self.tail = self.dummy

    def get(self, index: int) -> int:
        curr = self.dummy.next # 從第一個真正的節點開始
        i = 0
        # 只要還有下一個節點，而且還沒走到目標 index 就繼續走
        while curr and i < index:
            curr = curr.next
            i += 1
            
        # 如果走完迴圈 curr 還有東西（沒有超出邊界），就回傳它的值
        if curr:
            return curr.val
        return -1

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        # 把新節點的 next 指向原本的第一個節點
        new_node.next = self.dummy.next
        # 把假頭的 next 指向新節點
        self.dummy.next = new_node
        
        # 如果原本鏈結串列是空的，那插入的第一個節點同時也會是尾巴
        if new_node.next is None:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        new_node = ListNode(val)
        # 直接把現在的尾巴接到新節點上
        self.tail.next = new_node
        # 更新尾巴指標到新節點
        self.tail = new_node

    def remove(self, index: int) -> bool:
        curr = self.dummy
        i = 0
        # 要刪除節點，我們必須停留在它的「前一個」節點
        while curr.next and i < index:
            curr = curr.next
            i += 1
            
        # 如果 curr.next 存在，代表我們順利找到了要刪除的目標
        if curr.next:
            # 如果我們剛好要刪掉的是最後一個（尾巴）節點，記得要更新 tail 指標
            if curr.next == self.tail:
                self.tail = curr
                
            # 刪除操作：把前一個節點的 next，直接跳過目標，指向目標的 next
            curr.next = curr.next.next
            return True
            
        # 如果迴圈提早結束，代表 index 超出範圍了
        return False

    def getValues(self) -> list[int]:
        res = []
        curr = self.dummy.next
        while curr:
            res.append(curr.val)
            curr = curr.next
        return res