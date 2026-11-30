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
text = "Big datta is big and data is useful"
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
