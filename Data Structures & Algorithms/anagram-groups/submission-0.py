class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)
        
        for s in strs:
            # 將字串排序。例如 "eat" 變成 ['a', 'e', 't']
            # 但字典的 Key 必須是不可變的 (Immutable)，所以要轉回 tuple 或 string
            key = "".join(sorted(s))
            
            # 把原始字串 s 丟進對應的分類裡
            ans[key].append(s)
            
        # 最後只要回傳字典裡所有的 Value 即可
        return list(ans.values())

            