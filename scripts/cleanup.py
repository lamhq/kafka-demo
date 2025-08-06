# type: ignore

# %% delete consumer
%%bash
curl -s -X DELETE 'http://localhost:8082/consumers/test-consumer-group/instances/consumer-1' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#get--consumers-(string-group_name)-instances-(string-instance)-records


# %% delete topic
%%bash
curl -s -X DELETE 'http://localhost:8082/v3/clusters/5L6g3nShT-eMCtK--X86sw/topics/test-topic' | jq
# https://docs.confluent.io/platform/current/kafka-rest/api.html#delete--clusters-cluster_id-topics-topic_name
