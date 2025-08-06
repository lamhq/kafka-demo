# type: ignore

# %% get schemas
%%bash
curl -s 'http://localhost:8081/subjects' | jq
# https://docs.confluent.io/platform/current/schema-registry/develop/api.html#get--subjects


# %% get schema
%%bash
curl -s 'http://localhost:8081/subjects/test-topic-key/versions/1' | jq
# https://docs.confluent.io/platform/current/schema-registry/develop/api.html#get--subjects-(string- subject)-versions-(versionId- version)


# %%
