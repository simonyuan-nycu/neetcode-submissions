class Solution:
    def encode(self, strs: List[str]) -> str:
        # 優化：使用 generator 與 join，比字串相加 (+) 快非常多
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        
        while i < len(s):
            # 優化：使用內建的 find 方法從索引 i 開始尋找 '#'
            j = s.find('#', i)
            
            # 取得原始字串的長度
            length = int(s[i:j])
            
            # 擷取字串並加入結果
            result.append(s[j + 1 : j + 1 + length])
            
            # 更新指標到下一個字串的開頭位置
            i = j + 1 + length
            
        return result