from elasticsearch import Elasticsearch

# Connect to Elasticsearch
es = Elasticsearch("http://localhost:9200")

query = "What is hybrid search in Elasticsearch?"

response = es.search(
    index="hybrid_rag_index",
    query={
        "match": {
            "content": query
        }
    }
)

for hit in response["hits"]["hits"]:
    print(hit["_source"]["content"])
