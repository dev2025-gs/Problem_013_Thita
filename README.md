# Middle of the Linked List

## 🧩 Problem Description

Given the `head` of a **singly linked list**, return the **middle node** of the linked list.

If there are **two middle nodes**, return the **second middle node**.
(https://thita.ai/problems/middle-of-the-linked-list)

---

## 📌 Examples

### Example 1

**Input:**
head = [1,2,3,4,5]


**Output:**
[3,4,5]


**Explanation:**  
The middle node of the list is node with value `3`.

---

### Example 2

**Input:**
head = [1,2,3,4,5,6]


**Output:**
[4,5,6]


**Explanation:**  
The list has two middle nodes with values `3` and `4`.  
According to the problem requirement, we return the **second middle node**, which is `4`.

---

## 🔒 Constraints

- The number of nodes in the list is in the range **[1, 100]**
- `1 <= Node.val <= 100`

---

## 💡 Approach

To solve this problem efficiently, we can use the **Two-Pointer Technique**:

- Initialize two pointers:
  - `slow` pointer → moves one step at a time
  - `fast` pointer → moves two steps at a time
- Traverse the list until the `fast` pointer reaches the end.
- When the loop ends, the `slow` pointer will be at the **middle node**.
- If the list has an even number of nodes, this naturally returns the **second middle node**, as required.

---

## 🚀 Key Takeaways

- Using two pointers allows us to find the middle in a **single pass**.
- This avoids counting nodes first, making the solution more efficient.
- The approach automatically handles both odd and even length lists.

---

## 🏷️ Tags

- Linked List
- Two Pointers
- Fast & Slow Pointer Technique

---
## Notes

Source for solution: https://www.geeksforgeeks.org/dsa/write-a-c-function-to-print-the-middle-of-the-linked-list/
