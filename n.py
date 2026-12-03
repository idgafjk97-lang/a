exp 2
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
text = [
    "It was the best of times",
    "it was the worst of times",
    "it was the age of wisdom",
    "it was the age of foolishness"]
# Count Vectorization
cv = CountVectorizer()
X = cv.fit_transform(text)
print("Vocabulary:", sorted(cv.vocabulary_))
print("Document Vectors:\n", X.toarray())
# New document
new = ["the the the times"]
print("New Vector:\n", cv.transform(new).toarray())
# TF-IDF Vectorization
tfidf = TfidfVectorizer()
T = tfidf.fit_transform(text)
print("TF-IDF Vocabulary:", sorted(tfidf.vocabulary_))
print("IDF Values:", tfidf.idf_)
print("TF-IDF Vector:\n", T[0].toarray())





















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
