class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.length() != t.length()) {
            return false;
        }

        std::unordered_map<char, int> table;
        std::unordered_map<char, int> table1;

        for (int i = 0; i < s.length(); i++) {
            table[s[i]]++;
            table1[t[i]]++;
        }

        return table == table1;
    }
};
