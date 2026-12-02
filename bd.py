exp 4 [matrix multiplication]
a = [[1,2],[3,4]]
v = [10,20]
#map phase
mapped = []
for i in range(len(a)):
  for j in range(len(v)):
    product = a[i][j] * v[j]
    mapped.append((i, product))
print("Map Output:", mapped)
#Reduce pahse
result = {}
for row, value in mapped:
  if row not in result:
    result[row] = 0
  result[row] += value
#final op
print("\n Final Result:")
for row in result:
  print("Row", row, ":", result [row])
==============================================================
exp 5 word count
text = "Big data is big and data is useful"
#Map phase
words = text.lower().split()
mapped = []
for i in words:
  mapped.append((i,1))
print("Mapped Output:", mapped)
#Reduce phase
result = {}
for i, count in mapped:
  if i not in result:
    result[i] = 0
  result[i] += count
print("\n Word Count: ")
for i, count in sorted(result.items()):
  print(i, ":", count)
===============================================================
exp 6,7,8
read:
{
  "Course" : "BTech CSE (AI/ML)"
}
$group: groups students by their course
{
  "$group": {
    "_id": "$Course"
  }
}

$count:
"totalStudents"

$sort: ["Name": The field by which you want to sort. 1: Sort in ascending order (A → Z). 
-1: Sort in descending order (Z → A).]
{"Name": 1}

$match:
{"Course" : "MBBS"}
============================================================
EXP 9 BLOOM FILTER
size = 10
bit_array = [0] * size
def hash1(item):
  return sum(ord(c) for c in item) % size
def hash2(item):
  return sum (ord(c) * 2 for c in item) % size
def insert(item):
  bit_array[hash1(item)] = 1
  bit_array[hash2(item)] = 1
def search(item):
  return bit_array[hash1(item)] == 1 and bit_array[hash2(item)] == 1
insert("apple")
insert("banana")
insert("mango")
print("Bit Array:", bit_array)
#test membership
print("Apple: ", search("apple"))
print("Banana: ", search("banana"))
print("Orange: ", search("orange"))
==========================================================
exp 10 Apriori
from itertools import combinations
transactions = [
  ['Milk', 'Bread' , 'Butter'],
  ['Bread', 'Butter'],
  ['Milk', 'Bread'],
  ['Milk', 'Bread' , 'Butter']]
min_support = 2
items = set(item for t in transactions for item in t)
for size in range(1, len(items) + 1):
  print(f"\n Frequent {size} - itemsets: ")
  for combo in combinations(sorted(items), size):
    count = sum(set(combo).issubset(t) for t in transactions)
    if count>= min_support:
                print(combo, "Support: ", count)
===============================================================
exp 11 pagerank
graph = {
  'a' : ['b','c'],
  'b' : ['c'],
  'c' : ['a']}
#pagerank
pages = graph.keys()
n = len(pages)
rank = {page: 1/n for page in pages}
d = 0.85
iterations = 10
for _ in range(iterations):
  new_rank = {}
  for page in pages:
    score = (1-d)/n
    for p in pages:
      if page in graph[p]:
        score += d*rank[p] / len(graph[p])
    new_rank[page] = score
  rank = new_rank
print("PageRank Scores:")
for page, score in rank.items():
  print(page, ":", round(score, 4))
=============================================================
LAB 4
Aim: 
To demonstrate matrix multiplication using MapReduce.
Theory:
MapReduce is a programming model used for processing large datasets in parallel across distributed systems/clusters of machines. It divides a task into 2 major phases:
MAP PHASE:
-	The mapper reads ip as key-value pairs
-	Each matrix element is multiplied by its corresponding vector element.
-	Intermediate key-value pairs are generated.
SHUFFLE & SORT:
The framework groups all intermediate values with the same row key i together
REDUCER PHASE:
-	It receives the intermediate values grouped by their row index.
-	It adds all partial products belonging to the same row.
-	Outputs the final matrix-vector multiplication result.
FORMULA:
R = M x v
M & v are the matrix and vector
Each element is the result of
 
Yi = resulting value for row i.
 
ALGORITHM
Map phase
1.	Initialise the matrix and the vector
2.	Multiply it with the corresponding vector element Vj
3.	Generate an intermediate key-value pair.
{i, Aij * Vj}
4.	Emit the row index i as key and partial product as value.
Reduce phase
5.	Receive the intermediate values grouped by indices.
6.	Add all partial products belonging to the same row.
7.	calculate 
8.	output the final result.
CONCLUSION
Matrix multiplication was successfully implemented, with the output R [] as a result of multiplying matrix [] and vector [].






















LAB 5
Aim: 
To implement the word count problem using MapReduce.
Theory: 
MapReduce is a programming model used to process large datasets in parallel across distributed systems, it divides the task into 2 major phases:
MAP PHASE:
-	The mapper reads the input text.
-	Converts all words to lowercase and tokenizes the sentences into individual words.
-	Each word is assigned a value of 1
-	Intermediate key-value pairs are generated in the format (word, 1).
SHUFFLE AND SORT
 It groups all intermediate values having the same word (key) together.
REDUCER PHASE:
-	It receives the words grouped with their corresponding values.
-	Count of identical words are added together.
-	Outputs the final frequency of each word.
FORMULA     
•	w = Word being counted.
•	n = Number of occurrences of the word in the input text.
Algorithm
Input: A text string.
Output: Frequency of each word.
1.	Start.
2.	Initialize the input text.
3.	Convert the text into lowercase.
4.	Split the text into individual words.
Map Phase: 
5.	Assign count 1 to each word and generate key-value pairs (word, 1).
6.	Initialize an empty dictionary for storing word counts.
Reduce Phase: 
Iterate through the mapped pairs and add the counts of identical words.
7.	Sort the words alphabetically.
8.	Display each word and its frequency.
9.	Stop.



                                  
LAB 6,7,8
Aim: 
To create documents and collections, perform CRUD operation and Aggregation in MongoDB.
Theory: 
MongoDB is a NoSQL, document-oriented database used to store, manage and retrieve data. Unlike relational databases that store data in tables and rows, MongoDB stores data in flexible, JSON-like documents in BSON format.
Purpose of MongoDB:
•	Store large amounts of structured and semi-structured data.
•	Retrieve and modify data efficiently.
•	Support flexible schemas.
•	Perform data analysis using aggregation operations.
Document: A document is an individual record in MongoDB, consisting of key-value pairs. Documents are stored in BSON format and can contain different fields and data types.
{ "Name": "Arunima",
  "Course": "BTech CSE",
  "Enrollment": "12345"}
Collection: A collection is a group of related documents, similar to a table in a relational database. A collection can contain multiple documents with different structures.
MongoDB follows the hierarchy:
Database → Collection → Documents
3. CRUD Operations
CRUD represents the four basic operations used to manage data in MongoDB.
Operation	Purpose	MongoDB method
Create	Insert new documents	insertOne()
Read	Retrieve documents	find()
Update	Modify existing documents	updateOne()
Delete	Remove documents	deleteOne()
•	Create: Adds new documents to a collection.
•	Read: Retrieves documents based on specified conditions.
•	Update: Modifies existing document fields.
•	Delete: Removes documents from the collection.
4. MongoDB Aggregation
•	Aggregation is used to process and analyze documents to obtain summarized results. MongoDB uses an Aggregation Pipeline, where documents pass through different stages and each stage performs a specific operation.
Aggregation operators
•	$group
Groups documents based on a specified field and can perform calculations such as counting or summing.
•	$sort
Arranges documents in ascending or descending order. 1 represents ascending order and -1 represents descending order.
•	$count
Counts the total number of documents passing through the aggregation stage.
•	$match
Filters documents based on specified conditions, similar to the WHERE clause in SQL.
Algorithm
A. Creating a Database, Collection and Document
1.	Open MongoDB Atlas and navigate to Data Explorer.
2.	Create a database with the required name.
3.	Create a collection inside the database.
4.	Insert a document containing the required fields.
5.	Execute the insertion operation.
6.	Verify that the document is displayed in the collection.
B. CRUD Operations
1.	Open the required collection.
2.	Create: Insert a new document using the Add Data option.
3.	Read: Retrieve documents using the Find operation.
4.	Update: Select a document, modify its fields and save the changes.
5.	Delete: Select a document and delete it.
6.	Verify the changes made to the collection.
C. Aggregation Operations
1.	Open the required collection and select the Aggregations tab.
2.	Create a new aggregation pipeline.
3.	Apply the $match stage to filter documents based on a condition.
4.	Apply the $group stage to group documents based on a specified field.
5.	Apply the $count stage to count the documents.
6.	Apply the $sort stage to arrange the documents in ascending or descending order.
7.	Execute the pipeline and observe the output.


























LAB 9 BLOOM FILTER
Theory
1. Bloom Filter
A Bloom Filter is a space-efficient probabilistic data structure used to test whether an element belongs to a set. It uses a bit array and multiple hash functions to perform membership testing efficiently.
Purpose of Bloom Filter:
•	Efficiently check whether an element may exist in a set.
•	Reduce memory usage.
•	Perform fast membership testing.
2. Bit Array
A bit array consists of bits initialized to 0. When an element is inserted, the positions calculated by the hash functions are set to 1.
3. Hash Functions
Hash functions map an element to specific positions in the bit array. Multiple hash functions improve membership testing.
4. Insert and Search Operations
•	Insert: Calculates hash positions and sets the corresponding bits to 1.
•	Search: Checks whether all calculated positions contain 1. If any position is 0, the element is definitely absent. If all are 1, the element may be present.
A Bloom Filter may produce false positives, but it does not produce false negatives under normal insertion-only operation.
Algorithm
Insert Operation
1.	Initialize a bit array of size 10 with all bits set to 0.
2.	Define two hash functions.
3.	Calculate the hash positions for the given element.
4.	Set the corresponding bit positions to 1.
5.	Repeat for all elements to be inserted.
Search Operation
1.	Accept the element to be searched.
2.	Calculate its hash positions using both hash functions.
3.	Check whether both corresponding bits are set to 1.
4.	If both bits are 1, the element may be present.
5.	If any bit is 0, the element is definitely absent.
6.	Display the membership result.
Working
Elements apple, banana, and mango are inserted into the Bloom Filter. Their hash values determine the positions set in the bit array. The membership of apple, banana, and orange is then tested.
Conclusion
The Bloom Filter was successfully implemented using a bit array and two hash functions. It efficiently performs probabilistic membership testing with low memory usage, although false positives may occur.




























LAB 10
Theory
1. Apriori Algorithm
The Apriori Algorithm is a data mining algorithm used to identify frequent itemsets and association rule mining in transactional datasets. It is commonly used in market basket analysis to discover items that frequently occur together.
Purpose:
•	Association rule mining
•	Identify frequently purchased items.
•	Discover relationships between items.
•	Analyze customer purchasing patterns.
•	Support product recommendations.
Association rule mining is a rule-based data mining and machine learning technique used to uncover "if-then" relationships (X → Y) among items in large datasets
2. Support
Measures how frequently the itemset appears in the entire dataset.
 
3. Confidence
Measures the likelihood that item Y is purchased when item X is purchased.
 
4. Lift
Measure the strength of association b/w 2 items 
[Measures how much more often X and Y occur together than expected if they were statistically independent.]
 
5. Minimum Support
Minimum support is the threshold used to determine whether an itemset is frequent. An itemset is considered frequent if its support count is greater than or equal to the minimum support.
6. Apriori Principle
The Apriori principle states that if an itemset is frequent, all of its subsets must also be frequent. If an itemset is infrequent, its larger itemsets can be eliminated from consideration.
Algorithm
1.	Initialize the transaction dataset.
2.	Set the minimum support threshold.
3.	Find all unique items in the dataset.
4.	Generate combinations of items of different sizes.
5.	Count the number of transactions containing each itemset.
6.	Compare the support count with the minimum support threshold.
7.	If the support count is greater than or equal to the threshold, display the itemset as frequent.
8.	Repeat for larger itemsets until all combinations are checked.
Working
Given transactions containing Milk, Bread and Butter, the algorithm generates 1-itemsets, 2-itemsets and 3-itemsets.
For minimum support = 2, itemsets appearing in at least two transactions are considered frequent.
Conclusion
The Apriori algorithm was successfully implemented in Python to identify frequent itemsets from a transactional dataset. Item combinations satisfying the minimum support threshold were identified, demonstrating the use of Apriori in market basket analysis and frequent pattern mining.















LAB 11
AIM:
To demonstrate the working of the PageRank Algorithm
THEORY:
PageRank is a link-analysis algorithm that ranks web pages by measuring their relative importance based on incoming links. A page carries more weight if other high-ranking pages link to it, and it splits its own rank across its outgoing links
It uses a directed graph where nodes represent pages and edges represent hyperlinks.
FORMULA:
 
Algorithm
1.	Create a directed graph representing web pages and their links.
2.	Initialize PageRank of every page to \(1/N\).
3.	Set damping factor \(d=0.85\).
4.	Calculate new PageRank scores using incoming links.
5.	Repeat the calculation for a fixed number of iterations.
6.	Display the final PageRank scores.
Working
•	Pages A, B, and C are represented as nodes.
•	A links to B and C.
•	B links to C.
•	C links to A.
•	Initially, all pages have equal rank.
•	The PageRank scores are updated for 10 iterations using the damping factor.
APPLICATION: search engine ranking, academic citation analysis, text summarisation, friend/connection recommendation, spam detection, product recommendation, fyp customisation, urban planning etc

VIVA
BIG data refers to extremely large, complex and rapidly growing datasets that cannot be process, stored, managed and analysed efficiently using traditional data processing techniques or tools.
Improves decision maing, prediction and forecasting, real time analysis, innovation and operational efficiency.
Amazon.
Types: unstructures, semi, structures and quasi [irregular patterns and info that can be identified and processed.]
Vs: volume [size], variety [diff structures], velocity [speed of d generated], veracity [quality], value [insights obtained], variability [changes in data, patterns, meaning, frequency etc]
Ex: healthcare, ecommerce, social media, transportation, education, govt and smart cities.
HADOOP:
An opensource framework used for distributed storage and processing of huge datasets across clusters of computers.
Works by dividing data and computations across multiple machines. Allows scaling, fault tolerance and parallel processing
MAIN COMPONENTS:
1.	HADOOP DISTRIBUTED FILE SYSTEM [HDFS]: it is responsible for distributed storage of large datasets.
2.	YET ANOTHER RESOURCE NEGOTIATOR [YARN]: it manages cluster resources and job scheduling.
3.	MAPREDUCE: it is a distributed programming model used to process large datasets in parallel
HDFS → Store
YARN → Manage
MapReduce → Process
NAME NODE: master node that manages the metadata of the files [file name, permissions, locations which datanode contains which block etc]
DATANODE: slave nodes that store the actual data [ store data blocks, reading and writing data, sending periodic heartbeats, block creation, deletion and replication as instructed]

HDFS CLIENT: user that interacts with hdfs.
WORKING OF HDFS
HDFS mainly involves 2 operations [WRITE ONCE, READ MANY]
WRITING A FILE TO HDFS
1.	CLIENT REQUEST: Client sends a request to the NameNode to create a file.
2.	NameNode: it determines which DataNode should store the file’s blocks.
3.	DataNode: a large file is divided into smaller blocks [typically 128MB]
 
4.	Block distribution: The blocks are stored on different DataNodes.
 
5.	Replication: HDFS creates multiple copies of each block according to the configured replication factor.
 
This protects the data if a DataNode fails.
READING A FILE FROM HDFS
1.	The client requests the file from the NameNode
2.	The NameNode provides the locations of the required blocks
3.	The client directly contacts the DataNode
4.	DataNode send the blocks to the client
5.	The client combines the blocks to reconstruct the original file
FAULT TOLERANCE:
By data replications, stores multiple copies of the same block across different datanodes.
1.	HEARTBEATS: DataNode periodically send heartbeat messages to NameNode.
 
If the NameNode stops receiving heartbeats from a DataNode, it considers that DataNode potentially failed.
RE-REPLICATION: if a DN fails and some blocks no longer have the required number of replicas, Hadoop automatically creates new replicas on healthy DN
