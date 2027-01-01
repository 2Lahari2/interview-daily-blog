---
title: "Interview Daily — 2027-01-01"
date: 2027-01-01 07:47:00 +0530
layout: post
categories: [interview-daily]
---

# Interview Daily

### SDE-2 preparation digest · Friday, 01 January 2027

A concise, source-linked summary of recent interview experiences.

> Candidate-reported details and AI-generated preparation notes are kept separate.

---

## Today's snapshot

- **2** relevant company reports
- **5** distinct questions
- **3** worked preparation notes

## Reading checklist

<ul class="reading-checklist" data-edition="2027-01-01">
<li><label><input type="checkbox" data-task-id="q01-greyorange"> GreyOrange: Given a binary array, sort it.</label></li>
<li><label><input type="checkbox" data-task-id="q02-greyorange"> GreyOrange: Implement a Min Stack using a List.</label></li>
<li><label><input type="checkbox" data-task-id="q03-greyorange"> GreyOrange: Implement methods for driver matching in a ride-sharing system (with variations).</label></li>
<li><label><input type="checkbox" data-task-id="q04-greyorange"> GreyOrange: Given a set of courses and dependencies between them, find one valid order in which all courses can be completed.</label></li>
<li><label><input type="checkbox" data-task-id="q05-stripe"> Stripe: Parse data, map it into a structured object, and perform operations on it.</label></li>
</ul>

<p class="checklist-progress" data-progress-for="2027-01-01"></p>

---

## Company reports

### GreyOrange — SDE 2

- **Location:** Gurugram
- **Interview date:** Not stated
- **Report published:** Not stated

A candidate with 4 years of experience completed three technical interview rounds at GreyOrange for an SDE 2 role, covering framework fundamentals, Min Stack, binary array sorting, concurrency, Kafka, ride-sharing driver matching, and course scheduling.

**Interview rounds**

- **Technical Round 1 (Face-to-Face):** Project discussion, Basics of frameworks
  - Given a binary array, sort it
  - Implement Min Stack using List
- **Technical Round 2 (Face-to-Face):** Project discussion, Kafka basics, Concurrency concepts, Data structures
  - Implement methods for driver matching in a ride-sharing system (with variations)
- **Final Technical Round (Virtual):** Problem Solving
  - Many courses are given. Find one valid order in which all courses can be completed given dependencies between courses.

**Original report:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

### Stripe — SDE-2

- **Location:** Not stated
- **Interview date:** October 2026
- **Report published:** Not stated

A candidate with over 3 years of experience interviewed for an SDE-2 role at Stripe in October 2026, undergoing an online assessment on data parsing and mapping followed by a live timed coding round focused on modular code design.

**Interview rounds**

- **Round 1 (Online Assessment):** Data parsing, Object mapping
  - A 3-part question where the candidate had to parse data, map it into a structured object, and perform operations on it.
- **Technical Coding Round:** Modular code under time pressure

**Original report:** [Medium](https://medium.com/@rainishu111/interview-experience-at-stripe-sde2-october-2026-c7923e87b6d4)

---

## Questions to prepare

### Q01. Given a binary array, sort it.

**GreyOrange** · Technical Round 1 (Face-to-Face) · DSA

**Reported context:** Input is a binary array (containing only 0s and 1s).

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Two-pointer partition (single-pass in-place) or counting 0s (two-pass). The two-pointer approach partitions the array around value 0, swapping elements such that all 0s move to the left and 1s to the right in O(N) time and O(1) auxiliary space.

**Assumptions**

- Array contains only elements with values 0 or 1.
- In-place modification of the input array is permitted.

**Step-by-step**

1. Initialize two pointers: 'left' at index 0 and 'right' at index n - 1.
2. While left < right, check nums[left] and nums[right].
3. If nums[left] == 0, left is already in correct place, increment left.
4. Else if nums[right] == 1, right is already in correct place, decrement right.
5. Else (nums[left] == 1 and nums[right] == 0), swap nums[left] and nums[right], increment left, and decrement right.
6. Alternatively, perform a count of zeros in one pass and overwrite the array in the second pass.

<details markdown="1">
<summary>View Java implementation</summary>

```java
public class BinaryArraySort {
    public static void sortBinaryArray(int[] nums) {
        if (nums == null || nums.length <= 1) {
            return;
        }
        int left = 0;
        int right = nums.length - 1;
        while (left < right) {
            if (nums[left] == 0) {
                left++;
            } else if (nums[right] == 1) {
                right--;
            } else {
                nums[left] = 0;
                nums[right] = 1;
                left++;
                right--;
            }
        }
    }
}
```

</details>

**Complexity:** Time: O(N) where N is the length of the array, as each pointer moves at most N times.; Space: O(1) auxiliary space since sorting is done strictly in-place..

**Design notes and trade-offs**

- Two-pointer swap minimizes writes compared to simple overwrite if already sorted.
- Counting sort approach requires 2 passes and 2N writes, whereas two-pointer does at most N/2 swaps in 1 pass.
- If stability is required, two-pointer swaps are unstable; a separate buffer or stable partitioning would be needed.

**Follow-up practice**

- How would you sort an array with three distinct values (0, 1, 2)? Use the Dutch National Flag algorithm (3-way partitioning).
- How to handle the array if data arrives as a stream? Maintain a count of 0s and 1s or output directly to an external stream.
- Can we optimize for hardware branch prediction? Branchless arithmetic or bitwise counting (e.g., bit shifts / mask).

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q02. Implement a Min Stack using a List.

**GreyOrange** · Technical Round 1 (Face-to-Face) · DSA

**Reported context:** Implementation must use a List data structure.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Min Stack using a List data structure (e.g., java.util.ArrayList). To support push, pop, top, and getMin in O(1) time, each element stored in the List records both the value and the minimum value observed up to that element.

**Assumptions**

- Stack elements are 32-bit signed integers.
- Underflow operations (pop, top, getMin on empty stack) should throw NoSuchElementException.

**Step-by-step**

1. Create an inner class or int pair Node holding 'value' and 'minSoFar'.
2. Use a java.util.List<Node> as the underlying backing store.
3. push(val): If the list is empty, minSoFar is val. Otherwise, minSoFar is Math.min(val, list.get(list.size() - 1).minSoFar). Add new Node(val, minSoFar) to the end of the list.
4. pop(): Check if list is empty (throw NoSuchElementException). Remove and return the element at index list.size() - 1.
5. top(): Check if list is empty. Return list.get(list.size() - 1).val.
6. getMin(): Check if list is empty. Return list.get(list.size() - 1).minSoFar.

<details markdown="1">
<summary>View Java implementation</summary>

```java
import java.util.ArrayList;
import java.util.List;
import java.util.NoSuchElementException;

public class MinStack {
    private static class Node {
        final int val;
        final int min;
        Node(int val, int min) {
            this.val = val;
            this.min = min;
        }
    }

    private final List<Node> stack;

    public MinStack() {
        this.stack = new ArrayList<>();
    }

    public void push(int val) {
        int currentMin = stack.isEmpty() ? val : Math.min(val, stack.get(stack.size() - 1).min);
        stack.add(new Node(val, currentMin));
    }

    public void pop() {
        if (isEmpty()) {
            throw new NoSuchElementException("Stack is empty");
        }
        stack.remove(stack.size() - 1);
    }

    public int top() {
        if (isEmpty()) {
            throw new NoSuchElementException("Stack is empty");
        }
        return stack.get(stack.size() - 1).val;
    }

    public int getMin() {
        if (isEmpty()) {
            throw new NoSuchElementException("Stack is empty");
        }
        return stack.get(stack.size() - 1).min;
    }

    public boolean isEmpty() {
        return stack.isEmpty();
    }

    public int size() {
        return stack.size();
    }
}
```

</details>

**Complexity:** Time: push: O(1) amortized, pop: O(1), top: O(1), getMin: O(1).; Space: O(N) auxiliary space, where N is the number of elements in the stack..

**Design notes and trade-offs**

- Storing pairs (val, min) in each node trades off space (storing an extra int per entry) to guarantee O(1) getMin without search.
- Alternative: Maintain two separate lists (one for values, one for minimums with counts). Saves memory when duplicates occur, but increases logic complexity.
- ArrayList dynamic resizing amortizes push cost to O(1); using LinkedList would avoid reallocation overhead but introduce per-node pointer overhead.

**Follow-up practice**

- How to achieve thread safety? Use synchronized methods, ReentrantLock, or wrap with a thread-safe List/structure.
- How can you achieve O(1) space overhead without storing minSoFar? Encode difference (val - min) using long integers to handle overflow.
- What happens if elements are generic Comparable<T>? Change primitive ints to Comparable<T> and use compareTo for min evaluation.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q03. Implement methods for driver matching in a ride-sharing system (with variations).

**GreyOrange** · Technical Round 2 (Face-to-Face) · LLD

**Reported context:** Included multiple variations during the discussion; specific method signatures or matching algorithms not detailed.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

*Not enough source detail for a reliable worked explanation. The reported question is preserved without inventing constraints.*

### Q04. Given a set of courses and dependencies between them, find one valid order in which all courses can be completed.

**GreyOrange** · Final Technical Round (Virtual) · DSA

**Reported context:** Courses have prerequisite dependencies; standard topological ordering problem.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Topological Sort using Kahn's algorithm (BFS with in-degree counting). Nodes with in-degree 0 have no unmet prerequisites and can be scheduled immediately. Processing a course decrements the in-degree of dependent courses.

**Assumptions**

- Courses are labeled from 0 to numCourses - 1.
- Each pair [a, b] in prerequisites implies b must be taken before a (b -> a).
- If dependencies contain a cycle or valid ordering is impossible, return an empty array.

**Step-by-step**

1. Construct an adjacency list representation of the directed graph where an edge u -> v means course u is a prerequisite for course v.
2. Calculate the in-degree for each course (number of prerequisites).
3. Add all courses with in-degree 0 into a FIFO queue.
4. Initialize an array 'order' of size numCourses and index counter 'index = 0'.
5. While the queue is not empty: dequeue a course u, record it at order[index++], and for each dependent course v in u's neighbor list, decrement in-degree[v].
6. If in-degree[v] becomes 0, add v to the queue.
7. After queue exhaustion, check if index == numCourses. If true, return 'order'; otherwise, a cycle exists (return empty array indicating impossible schedule).

<details markdown="1">
<summary>View Java implementation</summary>

```java
import java.util.ArrayList;
import java.util.LinkedList;
import java.util.List;
import java.util.Queue;

public class CourseSchedule {
    public static int[] findOrder(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>(numCourses);
        for (int i = 0; i < numCourses; i++) {
            graph.add(new ArrayList<>());
        }
        int[] inDegree = new int[numCourses];
        for (int[] pre : prerequisites) {
            int dest = pre[0];
            int src = pre[1];
            graph.get(src).add(dest);
            inDegree[dest]++;
        }

        Queue<Integer> queue = new LinkedList<>();
        for (int i = 0; i < numCourses; i++) {
            if (inDegree[i] == 0) {
                queue.offer(i);
            }
        }

        int[] order = new int[numCourses];
        int index = 0;
        while (!queue.isEmpty()) {
            int curr = queue.poll();
            order[index++] = curr;
            for (int neighbor : graph.get(curr)) {
                inDegree[neighbor]--;
                if (inDegree[neighbor] == 0) {
                    queue.offer(neighbor);
                }
            }
        }

        return (index == numCourses) ? order : new int[0];
    }
}
```

</details>

**Complexity:** Time: O(V + E) where V = numCourses and E = prerequisites.length.; Space: O(V + E) to store the adjacency list graph, queue, and in-degree tracking array..

**Design notes and trade-offs**

- Kahn's BFS algorithm directly detects cycles (queue empties before visiting all V vertices) without needing 3-state visited colors.
- DFS alternative (using recursion and state array 0=unvisited, 1=visiting, 2=visited) also works in O(V + E) but risks recursion stack overflow on deep linear chains.

**Follow-up practice**

- What if prerequisites specify weights (course durations) and we need the earliest completion time? Use Critical Path Method (CPM) / longest path on DAG.
- How to return all possible topological orderings? Use backtracking with dynamic in-degree updates.
- How to scale this across a distributed scheduler like Airflow/Celery? Partition tasks into DAG stages and push zero-in-degree tasks to worker queues.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q05. Parse data, map it into a structured object, and perform operations on it.

**Stripe** · Round 1 (Online Assessment) · Backend

**Reported context:** 3-part question from an online assessment; specific input format and operations not provided.

**Source:** [Medium](https://medium.com/@rainishu111/interview-experience-at-stripe-sde2-october-2026-c7923e87b6d4)

*Not enough source detail for a reliable worked explanation. The reported question is preserved without inventing constraints.*

---

## Trend watch

No repeated question pattern is supported by today's reports.

---

## Sources

- [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role) — published: Not supplied by search provider
- [Medium](https://medium.com/@rainishu111/interview-experience-at-stripe-sde2-october-2026-c7923e87b6d4) — published: Not supplied by search provider

---

*Interview reports are candidate-submitted/public posts and may be incomplete. Generated explanations are study aids; verify assumptions and code independently.*

<script src="{{ '/assets/js/checklist.js' | relative_url }}" defer></script>
