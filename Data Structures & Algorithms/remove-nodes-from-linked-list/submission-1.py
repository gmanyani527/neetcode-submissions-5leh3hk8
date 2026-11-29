class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        arr = []
        cur = head

        while cur:
            arr.append(cur)
            cur = cur.next

        if not arr:
            return None

        dummy = ListNode(0, head)

        rightMax = float('-inf')
        rightMaxNode = None

        for i in range(len(arr) - 1, -1, -1):
            if arr[i].val >= rightMax:
                rightMax = arr[i].val
                rightMaxNode = arr[i]
            else:
                if i == 0:
                    dummy.next = rightMaxNode
                else:
                    arr[i - 1].next = rightMaxNode

        return dummy.next