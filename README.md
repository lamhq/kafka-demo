# Kafka Demo

## TODO

- [ ] send json message to a topic without defining schema
- [ ] subscribe json messages
- [ ] write REST Proxy guide
- [ ] write schema registry guide

## Link

- send message v2
- create consumer


## Snippets

Schema API snippets:
```sh
# List all subjects
curl http://localhost:8081/subjects

# Register a schema (subject)
curl -X POST -H "Content-Type: application/vnd.schemaregistry.v1+json" \
  --data '{"schema": "{\"type\":\"record\",\"name\":\"User\",\"fields\":[{\"name\":\"id\",\"type\":\"int\"},{\"name\":\"name\",\"type\":\"string\"}]}"}' \
  http://localhost:8081/subjects/test-topic-value/versions

# Get schema by ID
curl http://localhost:8081/schemas/ids/1

# Check compatibility
curl -X POST -H "Content-Type: application/vnd.schemaregistry.v1+json" \
  --data '{"schema": "{\"type\":\"record\",\"name\":\"User\",\"fields\":[{\"name\":\"id\",\"type\":\"int\"},{\"name\":\"name\",\"type\":\"string\"}]}"}' \
  http://localhost:8081/compatibility/subjects/user-topic-value/versions/latest
```

