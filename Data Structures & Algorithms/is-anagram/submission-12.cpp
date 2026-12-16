class Solution {
public:
    bool isAnagram(string s, string t) {
        map<char,int> seen;
        if (s.length() != t.length()) {
            return false;
        }
        for(int i=0;s[i]!='\0';i++){
            if(seen.count(s[i])){
                seen[s[i]]++;
            }else{
                seen[s[i]]=1;
            }
        }
        for(int i=0;t[i]!='\0';i++){
            if(seen.count(t[i])){
                if(seen[t[i]]==0){return false;}
                seen[t[i]]--;
            }else{
                return false;
            }
        }

        return true;

    }
};
