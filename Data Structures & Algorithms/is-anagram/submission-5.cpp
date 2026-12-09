class Solution {
public:
    bool isAnagram(string s, string t) {
        std::unordered_map <char,int> table;

        for(int i=0;i<s.length();i++){
            if(table.count(s[i])){
                table[s[i]]+=1;
            }else{
                table.insert({s[i], 1});
            }
        }
        std::unordered_map <char,int> table1;

        for(int i=0;i<t.length();i++){
            if(table1.count(t[i])){
                table1[t[i]]+=1;
            }else{
                table1.insert({t[i], 1});
            }
        }
        
        if(table==table1){
            return true;
        }else{
            return false;
        }
    }
};
