---
title: "Interview Daily — 2026-12-31"
date: 2026-12-31 07:47:00 +0530
layout: post
categories: [interview-daily]
---

# Interview Daily

### SDE-2 preparation digest · Thursday, 31 December 2026

A concise, source-linked summary of recent interview experiences.

> Candidate-reported details and AI-generated preparation notes are kept separate.

---

## Today's snapshot

- **4** relevant company reports
- **7** distinct questions
- **4** worked preparation notes

## Reading checklist

<ul class="reading-checklist" data-edition="2026-12-31">
<li><label><input type="checkbox" data-task-id="q01-greyorange"> GreyOrange: Given a binary array, sort it.</label></li>
<li><label><input type="checkbox" data-task-id="q02-greyorange"> GreyOrange: Implement a Min Stack using a list.</label></li>
<li><label><input type="checkbox" data-task-id="q03-greyorange"> GreyOrange: Implement methods for driver matching in a ride-sharing system (with variations).</label></li>
<li><label><input type="checkbox" data-task-id="q04-greyorange"> GreyOrange: Many courses are given. Find one valid order in which all courses can be completed, given that courses can have dependencies on each other.</label></li>
<li><label><input type="checkbox" data-task-id="q05-phonepe"> PhonePe: Implement a to-do application and review design and optimizations with an interviewer.</label></li>
<li><label><input type="checkbox" data-task-id="q06-phonepe"> PhonePe: Design the architecture for identifying a song from a short sample, including matching and binary storage.</label></li>
<li><label><input type="checkbox" data-task-id="q07-stripe"> Stripe: Clone an open-source repository with 2-3 failing tests and use an IDE debugger to find and fix the root issue.</label></li>
</ul>

<p class="checklist-progress" data-progress-for="2026-12-31"></p>

---

## Company reports

### GreyOrange — SDE 2

- **Location:** Gurugram, India
- **Interview date:** Not stated
- **Report published:** Not stated

A candidate with 4 years of experience interviewed for an SDE 2 position at GreyOrange across two face-to-face rounds in Gurugram and one virtual final round, covering DSA problems, Kafka, and ride-sharing driver matching.

**Interview rounds**

- **Technical Round 1 (Face-to-Face):** Project discussion, Framework basics, Data structures
  - Given a binary array, sort it
  - Implement Min Stack using List
- **Technical Round 2 (Face-to-Face):** Project discussion, Kafka basics, Concurrency, Data structures
  - Implement methods for driver matching in a ride-sharing system (with variations)
- **Final Technical Round (Virtual):** Problem solving, Course schedule dependencies, Graph traversal
  - Many courses are given. Find one valid order in which all courses can be completed, given that courses can have dependencies on each other.

**Original report:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

### PayPay — SDE-2

- **Location:** Japan
- **Interview date:** Not stated
- **Report published:** Not stated

A software engineer with 3.5 years of experience documented their interview loop for an SDE-2 role at PayPay Japan, consisting of a DSA assessment, HR screen, technical project deep dive, and a managerial high-level design round.

**Interview rounds**

- **DSA round:** Data structures and algorithms
- **HR Screening:** Candidate background, Follow-up questions
- **Technical + Project Deep Dive:** System design basics, HTTP status codes, Idempotency, Load balancers, Locks, ACID, Databases, Hash tables, Kafka, Project architecture
- **Managerial + HLD:** Engineering management, Candidate motivations, Past work

**Original report:** [PayPay Interview Experience for SDE-2 - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/paypay-interview-experience-for-sde-2)

### PhonePe — SDE-2 Backend

- **Location:** Bengaluru, India
- **Interview date:** September 2026
- **Report published:** Not stated

A candidate participated in a four-stage interview process for an SDE-2 Backend position at PhonePe in Bengaluru during September 2026, including implementing a to-do app, graph and set algorithms, and audio matching architecture.

**Interview rounds**

- **Round 1 — Technical discussion:** Application implementation, Design and optimizations
  - Implement a to-do application and review design and optimizations with an interviewer.
- **Round 2 — Two algorithm questions on graphs and sets:** Graphs, Sets, Algorithms
- **Round 3 — Technical discussion:** System architecture, Audio identification, Binary storage
  - Architecture for identifying a song from a short sample, including matching and binary storage.

**Original report:** [PhonePe SDE-2 Backend Interview Experience (Bengaluru, India, September 2026) | Frontend101](https://www.frontend101.com/blog/phonepe-backend-interview-2026-09-bengaluru)

### Stripe — SDE-2

- **Location:** Not stated
- **Interview date:** October 2026
- **Report published:** Not stated

A candidate shared their experience interviewing for an SDE-2 role at Stripe in October 2026, highlighting practical timed coding and a hands-on debugging round in an open-source repository.

**Interview rounds**

- **Coding Round:** Modular code design, Time management
- **Debugging Round:** Debugging, Open-source codebases, Test analysis
  - Clone an open-source repository with 2-3 failing tests and use an IDE debugger to find and fix the root issue (identified as a regex pattern issue).

**Original report:** [Medium](https://medium.com/@rainishu111/interview-experience-at-stripe-sde2-october-2026-c7923e87b6d4)

---

## Questions to prepare

### Q01. Given a binary array, sort it.

**GreyOrange** · Technical Round 1 (Face-to-Face) · DSA

**Reported context:** Input is an array consisting solely of binary values (0s and 1s).

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

To sort an array containing only 0s and 1s in-place with minimal writes and O(1) extra memory, we use a two-pointer partitioning approach (similar to Hoare's partition in QuickSort) or a single-pass counting approach. The two-pointer partition is optimal because it performs in-place swaps without needing a second pass to rewrite elements.

**Assumptions**

- The input contains only integers 0 and 1.
- Modifying the input array in-place is permitted.

**Step-by-step**

1. Initialize two pointers: 'left' at index 0 and 'right' at index n - 1.
2. While 'left' is less than 'right': advance 'left' as long as arr[left] == 0, and decrement 'right' as long as arr[right] == 1.
3. If 'left' is still strictly less than 'right', arr[left] must be 1 and arr[right] must be 0; swap arr[left] and arr[right], then increment 'left' and decrement 'right'.
4. Terminate when pointers cross. The array is partitioned such that all 0s precede all 1s in O(N) time and O(1) space.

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
                int temp = nums[left];
                nums[left] = nums[right];
                nums[right] = temp;
                left++;
                right--;
            }
        }
    }
}
```

</details>

**Complexity:** Time: O(N) where N is the length of the array, as each element is visited at most twice.; Space: O(1) auxiliary space as sorting is performed in-place..

**Design notes and trade-offs**

- Two-pointer swap vs Counting: Counting occurrences of 0s requires two passes (one to count, one to overwrite), but does fewer swaps. Two-pointer performs at most N/2 swaps in a single pass.
- Write minimization: If memory writes are expensive (e.g., flash memory), counting and only overwriting mismatched positions or pure pointer exchange can be weighed based on write costs.

**Follow-up practice**

- What if the array has 0s, 1s, and 2s? Use Dijkstra's Dutch National Flag 3-way partition algorithm.
- What if elements are objects where the key is 0/1 and stability is required? Two-pointer partition is not stable; an out-of-place buffer or a stable counting sort pass is required.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q02. Implement a Min Stack using a list.

**GreyOrange** · Technical Round 1 (Face-to-Face) · DSA

**Reported context:** Design and implement a stack data structure that supports retrieving the minimum element using an underlying list.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Implement a MinStack backed by an internal List (e.g., ArrayList) where each node stores both the value and the minimum value observed up to that element in the stack. This provides O(1) time complexity for push, pop, top, and getMin without requiring two separate synchronized structures.

**Assumptions**

- The stack holds standard 32-bit signed integers.
- Methods called on an empty stack should throw EmptyStackException rather than failing silently or returning arbitrary sentinels.

**Step-by-step**

1. Define an inner Node record or class holding two integer fields: 'val' and 'minAtLevel'.
2. Use a java.util.List<Node> (specifically an ArrayList) as the backing dynamic array.
3. On 'push(val)': if the list is empty, 'minAtLevel' is 'val'. Otherwise, 'minAtLevel' is min(val, list.get(list.size() - 1).minAtLevel). Append the new Node to the end of the list.
4. On 'pop()': check for underflow, then remove and return the element at index list.size() - 1.
5. On 'top()': check for underflow, then return list.get(list.size() - 1).val.
6. On 'getMin()': check for underflow, then return list.get(list.size() - 1).minAtLevel.

<details markdown="1">
<summary>View Java implementation</summary>

```java
import java.util.ArrayList;
import java.util.List;
import java.util.EmptyStackException;

public class MinStack {
    private static final class Node {
        final int val;
        final int minAtLevel;

        Node(int val, int minAtLevel) {
            this.val = val;
            this.minAtLevel = minAtLevel;
        }
    }

    private final List<Node> elements;

    public MinStack() {
        this.elements = new ArrayList<>();
    }

    public void push(int val) {
        int currentMin = elements.isEmpty() ? val : Math.min(val, elements.get(elements.size() - 1).minAtLevel);
        elements.add(new Node(val, currentMin));
    }

    public int pop() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        return elements.remove(elements.size() - 1).val;
    }

    public int top() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        return elements.get(elements.size() - 1).val;
    }

    public int getMin() {
        if (isEmpty()) {
            throw new EmptyStackException();
        }
        return elements.get(elements.size() - 1).minAtLevel;
    }

    public boolean isEmpty() {
        return elements.isEmpty();
    }

    public int size() {
        return elements.size();
    }
}
```

</details>

**Complexity:** Time: O(1) amortized time for push (due to ArrayList resizing); O(1) worst-case time for pop, top, and getMin.; Space: O(N) space where N is the number of elements pushed into the stack, as each element carries an extra integer for minAtLevel..

**Design notes and trade-offs**

- Single list with combined Node vs Two parallel Lists: Combined node ensures tight data locality and eliminates risk of desynchronization between value stack and min stack.
- O(1) space optimization trick (storing 2*x - min): Avoided here because it is prone to 32-bit integer overflow unless using 64-bit longs, and creates complex logic compared to explicit nodes.
- Thread safety: java.util.ArrayList is not thread-safe. If concurrent access is needed, wrap operations with synchronized blocks or use a ReentrantLock.

**Follow-up practice**

- How would you handle thread safety? Use synchronized methods or a ReentrantReadWriteLock (read locks for top/getMin, write locks for push/pop).
- How can we optimize memory if duplicates of minimums occur frequently? Use a second list storing pairs (minVal, count) only when a new minimum is pushed or matched.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q03. Implement methods for driver matching in a ride-sharing system (with variations).

**GreyOrange** · Technical Round 2 (Face-to-Face) · LLD

**Reported context:** Low-level design problem covering driver matching logic and variations in a ride-sharing platform.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

*Not enough source detail for a reliable worked explanation. The reported question is preserved without inventing constraints.*

### Q04. Many courses are given. Find one valid order in which all courses can be completed, given that courses can have dependencies on each other.

**GreyOrange** · Final Technical Round (Virtual) · DSA

**Reported context:** Graph traversal and dependency resolution problem requiring finding a valid topological sort order among courses with prerequisites.

**Source:** [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Model the course dependency requirements as a Directed Acyclic Graph (DAG) where a directed edge (u, v) indicates that course u must be taken before course v. Find a valid completion order using Kahn's algorithm (BFS topological sort using in-degrees). If the resulting order contains fewer than all courses, a directed cycle exists, making it impossible to complete all courses.

**Assumptions**

- Courses are zero-indexed from 0 to numCourses - 1.
- Prerequisite format: prerequisites[i] = [course, prerequisite], meaning prerequisite must be taken before course.
- If a valid schedule is impossible due to a cycle, returning an empty array is expected.

**Step-by-step**

1. Represent courses as vertices 0 to numCourses - 1. Build an adjacency list: Map<Integer, List<Integer>> or List<List<Integer>>.
2. Compute an in-degree array of size numCourses, where inDegree[v] represents the number of prerequisites required before course v can be taken.
3. Initialize a Queue<Integer> and enqueue all course IDs that have inDegree[c] == 0.
4. While the queue is not empty, poll a course, append it to the topological order result array, and iterate over all its outgoing neighbors.
5. For each neighbor, decrement its in-degree by 1. If its in-degree reaches 0, add it to the queue.
6. After the loop finishes, compare the count of courses in the topological order to numCourses. If count == numCourses, return the order; otherwise, return an empty array indicating a cycle.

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
            int dependency = prereq[1];
            graph.get(dependency).add(course);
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
            int current = queue.poll();
            order[index++] = current;
            for (int neighbor : graph.get(current)) {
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

**Complexity:** Time: O(V + E) where V is numCourses and E is prerequisites.length, since every vertex and edge is processed once.; Space: O(V + E) to store the adjacency list representation of the graph and in-degrees..

**Design notes and trade-offs**

- Kahn's Algorithm (BFS) vs DFS with cycle detection (3-color state): Kahn's algorithm avoids recursion depth limits (preventing StackOverflowError in Java for deep dependency chains) and detects cycles naturally.
- Array of Lists vs Map of Lists: Because courses are indexed from 0 to numCourses - 1, dynamic arrays provide O(1) index access without the hashing and boxing overhead of Map<Integer, List<Integer>>.

**Follow-up practice**

- What if courses are identified by arbitrary strings? Map strings to unique integer IDs using an internal HashMap, execute Kahn's algorithm, and map back to strings.
- What if we want lexicographically smallest order among valid schedules? Replace ArrayDeque with a PriorityQueue (min-heap).

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q05. Implement a to-do application and review design and optimizations with an interviewer.

**PhonePe** · Round 1 — Technical discussion · LLD

**Reported context:** Implementation of a to-do application accompanied by design and optimization discussions.

**Source:** [PhonePe SDE-2 Backend Interview Experience (Bengaluru, India, September 2026) | Frontend101](https://www.frontend101.com/blog/phonepe-backend-interview-2026-09-bengaluru)

*Not enough source detail for a reliable worked explanation. The reported question is preserved without inventing constraints.*

### Q06. Design the architecture for identifying a song from a short sample, including matching and binary storage.

**PhonePe** · Round 3 — Technical discussion · HLD

**Reported context:** High-level system design for audio fingerprinting/identification from a short audio sample, including audio matching and binary data storage.

**Source:** [PhonePe SDE-2 Backend Interview Experience (Bengaluru, India, September 2026) | Frontend101](https://www.frontend101.com/blog/phonepe-backend-interview-2026-09-bengaluru)

<details markdown="1">
<summary>Open detailed preparation notes</summary>

### Approach

Design an audio recognition system (similar to Shazam) based on acoustic fingerprinting. The system ingests raw audio, applies Fast Fourier Transform (FFT) to convert time-domain signals to frequency spectrograms, extracts local peak constellation points, and forms combinatoric hash pairs (f1, f2, delta_t). Identification matches hashes against a distributed index to find consistent time offsets, backed by cold blob storage for raw audio and high-throughput key-value storage for hash indices.

**Assumptions**

- The short sample is typically between 5 to 12 seconds in duration.
- The catalog size is 50M to 100M songs.
- Low latency SLA: Audio match response time must be under 1.5 seconds.

**Step-by-step**

1. 1. Ingestion & Preprocessing: Audio input (PCM/WAV/MP3) is decoded, downsampled to 11.025 kHz mono, and normalized.
2. 2. Spectrogram Generation: Run Short-Time Fourier Transform (STFT) with Hann windowing (e.g., 2048 samples, 50% overlap) to produce frequency-vs-time spectrograms.
3. 3. Peak Extraction & Fingerprinting: Identify local energy peaks across distinct frequency bands. For each anchor peak (f1, t1), pair it with subsequent peaks (f2, t2) within a target bounding box (t1 < t2 <= t1 + dt). Hash = Hash(f1, f2, t2 - t1). Associated record = (SongID, t1).
4. 4. Storage Architecture: Store raw audio and metadata in distributed object storage (S3/GCS/Ceph). Store fingerprint hashes in a distributed partitioned inverted index (e.g., Cassandra or RocksDB-backed custom index keyed by Hash32).
5. 5. Matching Engine: Query audio is fingerprinted on the fly. For each query hash, retrieve all matching (SongID, t_song). Calculate offset delta: offset = t_song - t_query. Group by SongID and plot histogram of offset frequencies. The song with a significant peak in the offset histogram indicates a temporal match.
6. 6. Verification: Threshold verification ensures false positive rates remain below 0.01% before serving the final track metadata.

**Complexity:** Time: Fingerprint generation: O(L log W) where L is query length and W is FFT window size. Hash lookup: O(K) where K is the number of hashes in a 5-10s sample (~1000-2000 hashes). Offset matching: O(M) where M is matched candidate records, processed via map/histogram in O(M).; Space: Index Storage: ~30-50 hashes per second of audio. For a 3-minute song: ~7,200 hashes. At 16 bytes per entry, ~115 KB index per song. 100M songs require ~11.5 TB of distributed index space..

**Design notes and trade-offs**

- Acoustic Fingerprinting vs Deep Neural Embeddings (e.g., CLMR/Wav2Vec): Fingerprinting is deterministic, highly resilient to background noise, and uses simple O(1) hash lookups, whereas embeddings require vector DBs (HNSW) and GPU inference which are significantly more expensive at 100M+ track scale.
- Partitioning Strategy: Partition hash index by Hash32 modulo num_partitions. Avoid partitioning by SongID, because matching requires querying by hash across the entire catalog.
- Binary Storage Tiering: Raw original audio files are stored in S3 with Glacier cold-storage transitions. Transcoded audio samples (30s previews) sit on CDNs. Fingerprint index lives in-memory/NVMe SSDs.

**Follow-up practice**

- How to handle heavy background noise? Adjust peak filtering with dynamic logarithmic thresholding based on local background noise floor.
- How to scale for 100k queries per second? Cache popular song hash hits in Redis, deploy stateless query fingerprinting workers behind a Load Balancer, and shard the hash index across a read-replica distributed cluster.

*AI-generated preparation material. Code has not been compiled or executed.*

</details>

### Q07. Clone an open-source repository with 2-3 failing tests and use an IDE debugger to find and fix the root issue.

**Stripe** · Debugging Round · Other

**Reported context:** Candidate clones a repository containing 2-3 failing unit tests; the root cause was identified as a regex pattern issue.

**Source:** [Medium](https://medium.com/@rainishu111/interview-experience-at-stripe-sde2-october-2026-c7923e87b6d4)

*Not enough source detail for a reliable worked explanation. The reported question is preserved without inventing constraints.*

---

## Trend watch

No repeated question pattern is supported by today's reports.

**Topics reported across companies**

- **LLD:** GreyOrange, PhonePe

---

## Sources

- [PayPay Interview Experience for SDE-2 - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/paypay-interview-experience-for-sde-2) — published: Not supplied by search provider
- [GreyOrange Interview Experience for SDE 2 Role - GeeksforGeeks](https://www.geeksforgeeks.org/interview-experiences/greyorange-interview-experience-for-sde-2-role) — published: Not supplied by search provider
- [Medium](https://medium.com/@rainishu111/interview-experience-at-stripe-sde2-october-2026-c7923e87b6d4) — published: Not supplied by search provider
- [PhonePe SDE-2 Backend Interview Experience (Bengaluru, India, September 2026) | Frontend101](https://www.frontend101.com/blog/phonepe-backend-interview-2026-09-bengaluru) — published: Not supplied by search provider

---

*Interview reports are candidate-submitted/public posts and may be incomplete. Generated explanations are study aids; verify assumptions and code independently.*

<script src="{{ '/assets/js/checklist.js' | relative_url }}" defer></script>
