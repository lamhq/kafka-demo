# type: ignore

# %% create topic
%%bash
curl -s -X POST 'http://localhost:8082/v3/clusters/5L6g3nShT-eMCtK--X86sw/topics' \
-H 'Content-Type: application/json' \
-d '{
    "topic_name": "test-topic",
    "partitions_count": 2,
    "replication_factor": 1
}' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#post--clusters-cluster_id-topics


# %% send message (json)
%%bash
curl -s -X POST 'http://localhost:8082/topics/test-topic' \
-H 'Content-Type: application/vnd.kafka.json.v2+json' \
-H 'Accept: application/vnd.kafka.v2+json, application/vnd.kafka+json, application/json' \
-d '{
    "records": [
        {
            "key": "bob",
            "value": {
                "id": 4,
                "name": "bob"
            }
        }
    ]
}' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#post--topics-(string-topic_name)


# %% create consumer (json)
%%bash
curl -s -X POST 'http://localhost:8082/consumers/test-consumer-group' \
-H 'Content-Type: application/vnd.kafka.json.v2+json' \
-d '{
    "name": "consumer-1",
    "format": "json",
    "auto.offset.reset": "earliest"
}' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#post--consumers-(string-group_name)


# %% fetch data for the topics
%%bash
curl -s 'http://localhost:8082/consumers/test-consumer-group/instances/consumer-1/records' \
-H 'Accept:  application/vnd.kafka.json.v2+json' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#get--consumers-(string-group_name)-instances-(string-instance)-records


# %% delete consumer
%%bash
curl -s -X DELETE 'http://localhost:8082/consumers/test-consumer-group/instances/consumer-1' \
-H 'Content-Type: application/vnd.kafka.v2+json' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#get--consumers-(string-group_name)-instances-(string-instance)-records


# %% delete topic
%%bash
curl -s -X DELETE 'http://localhost:8082/v3/clusters/5L6g3nShT-eMCtK--X86sw/topics/test-topic' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#delete--clusters-cluster_id-topics-topic_name

# %%
