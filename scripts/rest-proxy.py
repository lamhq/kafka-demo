# type: ignore

# %% get topics
%%bash
curl -s 'http://localhost:8082/v3/clusters/5L6g3nShT-eMCtK--X86sw/topics' | jq


# %% delete topic
%%bash
curl -s -X DELETE 'http://localhost:8082/v3/clusters/5L6g3nShT-eMCtK--X86sw/topics/test-topic' | jq


# %%
