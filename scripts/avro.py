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


# %% create key schema
%%bash
curl -s -X POST 'http://localhost:8081/subjects/test-topic-key/versions' \
-H 'Content-Type: application/vnd.schemaregistry.v1+json' \
-d '{
    "schema": "{\"type\":\"string\",\"name\":\"UserID\"}"
}' | jq
# 


# %% create value schema
%%bash
curl -s -X POST 'http://localhost:8081/subjects/test-topic-value/versions' \
-H 'Content-Type: application/vnd.schemaregistry.v1+json' \
-d '{
    "schema": "{\"type\":\"record\",\"name\":\"User\",\"fields\":[{\"name\":\"id\",\"type\":\"int\"},{\"name\":\"name\",\"type\":\"string\"}]}"
}' | jq
# 


# %% send message (avro)
%%bash
curl -s -X POST 'http://localhost:8082/topics/test-topic' \
-H 'Content-Type: application/vnd.kafka.avro.v2+json' \
-d '{
    "records": [
        {
            "key": "alice",
            "value": {
                "id": 1,
                "name": "alice"
            }
        }
    ],
    "key_schema_id": 1,
    "value_schema_id": 2
}' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#post--topics-(string-topic_name)


# %% create consumer instance (avro)
%%bash
curl -s -X POST 'http://localhost:8082/consumers/test-consumer-group' \
-H 'Content-Type: application/vnd.kafka.avro.v2+json' \
-d '{
    "name": "consumer-1",
    "format": "avro",
    "auto.offset.reset": "earliest"
}' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#post--consumers-(string-group_name)


# %% subscribe
%%bash
curl -s -X POST 'http://localhost:8082/consumers/test-consumer-group/instances/consumer-1/subscription' \
-H 'Content-Type: application/vnd.kafka.avro.v2+json' \
-d '{
    "topics": [
        "test-topic"
    ]
}' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#post--consumers-(string-group_name)-instances-(string-instance)-subscription


# %% get topics messages
%%bash
curl -s 'http://localhost:8082/consumers/test-consumer-group/instances/consumer-1/records' \
-H 'Accept: application/vnd.kafka.avro.v2+json' | jq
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
