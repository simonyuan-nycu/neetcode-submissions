/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    void reorderList(ListNode* head) {
        ListNode* fast=head;
        ListNode* slow=head;
        while (fast!=nullptr&&fast->next!=nullptr){
            fast = fast->next->next;
            slow = slow->next;
        }

        ListNode* prev=nullptr;
        ListNode* curr=slow->next;
        slow->next=nullptr;

        while (curr!=nullptr){
            ListNode* temp = curr->next;
            curr->next = prev;
            prev = curr;
            curr = temp;
        }

        while (prev!=nullptr){
            ListNode* tmp1 = head->next;
            ListNode* tmp2 = prev->next;
            head->next = prev;
            prev->next = tmp1;
            head = tmp1;
            prev = tmp2;
        }


    }
};
