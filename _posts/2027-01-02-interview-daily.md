---
title: "Interview Daily — 2027-01-02"
date: 2027-01-02 07:47:00 +0530
layout: post
categories: [interview-daily]
---

# Interview Daily

### SDE-2 preparation digest · Saturday, 02 January 2027

A concise, source-linked summary of recent interview experiences.

> Candidate-reported details and AI-generated preparation notes are kept separate.

---

## Today's snapshot

- **1** relevant company reports
- **4** distinct questions
- **3** worked preparation notes

## Reading checklist

<ul class="reading-checklist" data-edition="2027-01-02">
<li><label><input type="checkbox" data-task-id="q01-greyorange"> GreyOrange: Given a binary array, sort it.</label></li>
<li><label><input type="checkbox" data-task-id="q02-greyorange"> GreyOrange: Implement a Min Stack using a List.</label></li>
<li><label><input type="checkbox" data-task-id="q03-greyorange"> GreyOrange: Implement methods for driver matching in a ride-sharing system (with variations).</label></li>
<li><label><input type="checkbox" data-task-id="q04-greyorange"> GreyOrange: Given multiple courses and dependencies between them, find one valid order in which all courses can be completed.</label></li>
</ul>

<p class="checklist-progress" data-progress-for="2027-01-02"></p>

---

## Company reports

### GreyOrange — SDE 2

- **Location:** Gurugram
- **Interview date:** Not stated
- **Report published:** Not stated

A candidate with 4 years of experience completed a 3-round interview process for an SDE 2 role at GreyOrange, consisting of two face-to-face technical rounds in Gurugram and one virtual round. Questions covered sorting binary arrays, implementing Min Stack, driver matching in a ride-sharing system, and topological sorting of dependent courses.

**Interview rounds**

- **Technical Round 1 (Face-to-Face):** Project discussion, Framework basics
  - Given a binary array, sort it
  - Implement Min Stack using List
- **Technical Round 2 (Face-to-Face):** Project discussion, Kafka basics, Concurrency, Data structures
  - Implement methods for driver matching in a ride-sharing system (with variations)
- **Final Technical Round (Virtual):** Problem Solving
  - Many courses are given. Find one valid order in which all courses can be completed given dependencies between courses.

**Original report:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

---

## Questions to prepare

### Q01. Given a binary array, sort it.

**GreyOrange** · Technical Round 1 (Face-to-Face) · DSA

**Reported context:** Input is an array consisting only of binary values (0s and 1s).

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Two-pointer in-place partition (Dutch National Flag single-pivot or two-pointer partition). Alternatively, a two-pass counting approach counts zeros and overwrites the array. The optimal single-pass approach uses two pointers (left and right) or a write pointer to achieve O(N) time and O(1) space with minimal writes.

**Assumptions**

- Input array contains only primitive integers with values 0 and 1.
- The array can be modified in-place.

**Step-by-step**

1. 1. Check for null or edge cases where array length <= 1 (already sorted).
2. 2. Initialize two pointers: 'left' at index 0 and 'right' at index n - 1.
3. 3. While left < right, advance left if nums[left] == 0 and decrement right if nums[right] == 1.
4. 4. If left < right and nums[left] == 1 and nums[right] == 0, swap nums[left] and nums[right], then increment left and decrement right.
5. 5. Continue until left >= right. The array is partitioned such that all 0s precede all 1s in a single pass.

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
            while (left < right && nums[left] == 0) {
                left++;
            }
            while (left < right && nums[right] == 1) {
                right--;
            }
            if (left < right) {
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

**Complexity:** Time: O(N) where N is the length of the array, since each element is examined at most once.; Space: O(1) auxiliary space as sorting is performed in-place..

**Design notes and trade-offs**

- Two-pointer approach vs. Counting: Counting requires two passes (one to count 0s, another to overwrite), but involves simpler logic. Two-pointer partition is single-pass and minimizes array writes.
- Stability: This partition does not preserve original element order if objects associated with keys are present, but for primitive binary arrays, stability is irrelevant.

**Follow-up practice**

- What if the input contains three distinct values (0, 1, 2)? -> Dutch National Flag algorithm (3-way partitioning).
- What if the array is an immutable stream or distributed across multiple nodes? -> Count reduction per node/chunk and reconstruct.
- How to minimize write operations when writes are expensive (e.g., flash memory)? -> Two-pointer swap performs at most N/2 writes.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q02. Implement a Min Stack using a List.

**GreyOrange** · Technical Round 1 (Face-to-Face) · DSA

**Reported context:** Stack supporting push, pop, top, and retrieving the minimum element, explicitly implemented using a List data structure.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Design a MinStack using java.util.List (such as ArrayList). Each entry in the list can either store a composite node (value, current_min) or maintain two parallel lists (one for values, one for running minimums). Storing an entry pair (val, minAtThisState) in a single dynamic list ensures clean encapsulation and O(1) time complexity across push, pop, top, and getMin.

**Assumptions**

- Stack holds 32-bit signed integers.
- Standard stack underflow raises NoSuchElementException when pop/top/getMin is called on an empty stack.

**Step-by-step**

1. 1. Define an inner class or record `Element` containing `int val` and `int min`.
2. 2. Back the stack using `List<Element> list = new ArrayList<>()`.
3. 3. On push(x): If list is empty, min is x. Otherwise, min is min(x, list.get(list.size() - 1).min). Append new Element(x, min) to the end of the list.
4. 4. On pop(): Remove the element at list.size() - 1 after checking for underflow.
5. 5. On top(): Return the `val` of element at list.size() - 1 after checking for underflow.
6. 6. On getMin(): Return the `min` of element at list.size() - 1 after checking for underflow.

<details markdown="1">
<summary>View Java implementation</summary>

```java
import java.util.ArrayList;
import java.util.List;
import java.util.NoSuchElementException;

public class MinStackList {
    private static class Node {
        final int val;
        final int min;

        Node(int val, int min) {
            this.val = val;
            this.min = min;
        }
    }

    private final List<Node> list;

    public MinStackList() {
        this.list = new ArrayList<>();
    }

    public void push(int val) {
        int currentMin = list.isEmpty() ? val : Math.min(val, list.get(list.size() - 1).min);
        list.add(new Node(val, currentMin));
    }

    public int pop() {
        ensureNotEmpty();
        Node removed = list.remove(list.size() - 1);
        return removed.val;
    }

    public int top() {
        ensureNotEmpty();
        return list.get(list.size() - 1).val;
    }

    public int getMin() {
        ensureNotEmpty();
        return list.get(list.size() - 1).min;
    }

    public boolean isEmpty() {
        return list.isEmpty();
    }

    public int size() {
        return list.size();
    }

    private void ensureNotEmpty() {
        if (list.isEmpty()) {
            throw new NoSuchElementException("Stack is empty");
        }
    }
}
```

</details>

**Complexity:** Time: O(1) amortized for push (due to ArrayList resizing), O(1) worst-case for pop, top, and getMin.; Space: O(N) where N is the number of elements in the stack, storing an extra integer per element for current min..

**Design notes and trade-offs**

- Composite Node vs. Parallel Lists: Parallel lists use primitive arrays or separate Integer lists, but composite nodes prevent state desynchronization bugs.
- ArrayList vs. LinkedList: ArrayList has O(1) amortized append and O(1) tail removal with superior cache locality and lower per-node pointer overhead compared to LinkedList.
- Space optimization: Could store minimum only when it changes, but would require a secondary list or encoded delta values (2*val - min), which introduces integer overflow risks.

**Follow-up practice**

- How would you make this thread-safe? -> Use explicit locks (ReentrantLock) or synchronized blocks, or wrap List operations.
- Can you avoid storing the min at every entry to save space? -> Keep a separate min list and only push to it when val <= currentMin, or use difference encoding.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q03. Implement methods for driver matching in a ride-sharing system (with variations).

**GreyOrange** · Technical Round 2 (Face-to-Face) · LLD

**Reported context:** Focuses on driver matching logic within a ride-sharing application along with variations discussed during the interview.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

*Not enough source detail for a reliable worked explanation. The reported question is preserved without inventing constraints.*

### Q04. Given multiple courses and dependencies between them, find one valid order in which all courses can be completed.

**GreyOrange** · Final Technical Round (Virtual) · DSA

**Reported context:** Directed dependencies exist between courses; find a valid topological ordering.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Topological Sort using Kahn's Algorithm (BFS with in-degrees) or DFS post-order with cycle detection. Represent courses as directed graph where an edge (u -> v) means course u must be taken before course v. If a cycle is detected, no valid ordering exists.

**Assumptions**

- Courses are labeled 0 to numCourses - 1.
- Prerequisites are given as pairs [course, prerequisite].
- If a valid schedule cannot be formed due to circular dependencies, an empty array is returned.

**Step-by-step**

1. 1. Construct adjacency list representation of the directed graph and an array of in-degrees for all courses 0 to numCourses - 1.
2. 2. For each prerequisite pair [v, u] (u must precede v), add v to adj[u] and increment inDegree[v].
3. 3. Initialize a Queue with all courses having inDegree == 0.
4. 4. Initialize an array or list to store the topological order and a counter/index pointer.
5. 5. While queue is not empty: dequeue course curr, add to order, and iterate through all its neighbors.
6. 6. For each neighbor, decrement inDegree by 1. If inDegree becomes 0, enqueue neighbor.
7. 7. After the queue is exhausted, check if the number of courses processed equals numCourses. If yes, return the order; if no, a cycle exists and no valid order is possible (return empty array).

<details markdown="1">
<summary>View Java implementation</summary>

```java
import java.util.*;

public class CourseScheduleOrder {
    public static int[] findOrder(int numCourses, int[][] prerequisites) {
        List<List<Integer>> graph = new ArrayList<>(numCourses);
        for (int i = 0; i < numCourses; i++) {
            graph.add(new ArrayList<>());
        }
        int[] inDegree = new int[numCourses];
        for (int[] prereq : prerequisites) {
            int course = prereq[0];
            int pre = prereq[1];
            graph.get(pre).add(course);
            inDegree[course]++;
        }

        Queue<Integer> queue = new ArrayDeque<>();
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

        return index == numCourses ? order : new int[0];
    }
}
```

</details>

**Complexity:** Time: O(V + E) where V is numCourses and E is the number of prerequisite dependency pairs.; Space: O(V + E) to store the adjacency list graph and O(V) auxiliary space for queue and in-degree array..

**Design notes and trade-offs**

- Kahn's BFS vs. DFS: Kahn's algorithm is iterative, avoiding call-stack overflow on deep dependency chains, and detects cycles naturally via vertex count.
- Multiple Valid Orders: Topological order is not unique; any order satisfying dependencies is acceptable.

**Follow-up practice**

- What if courses can be taken in parallel? -> The number of queue levels in BFS represents the minimum semesters/time needed to complete all courses.
- How to return lexicographically smallest ordering? -> Replace the Queue with a PriorityQueue (Min-Heap), which changes time complexity to O(E + V log V).
- How to scale if dependencies don't fit into memory? -> Use distributed topological sorting or MapReduce-based reachability and level-synchronous BFS.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

---

## Trend watch

No repeated question pattern is supported by today's reports.

---

## Sources

- [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role) — published: Not supplied by search provider

---

*Interview reports are candidate-submitted/public posts and may be incomplete. Generated explanations are study aids; verify assumptions and code independently.*

<script src="{{ '/assets/js/checklist.js' | relative_url }}" defer></script>
