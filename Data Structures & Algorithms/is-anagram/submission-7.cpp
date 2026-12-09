class Solution {
public:
    bool isAnagram(string s, string t) {
        // 1. 長度不同直接排除
        if (s.length() != t.length()) {
            return false;
        }

        // 2. 建立大小為 26 的陣列，並將所有元素初始化為 0
        int count[26] = {0};

        // 3. 同步走訪：s 負責加，t 負責減
        for (int i = 0; i < s.length(); i++) {
            count[s[i] - 'a']++;
            count[t[i] - 'a']--;
        }

        // 4. 確認每個字母的淨次數是否都為 0
        for (int i = 0; i < 26; i++) {
            if (count[i] != 0) {
                return false;
            }
        }

        return true;
    }
};