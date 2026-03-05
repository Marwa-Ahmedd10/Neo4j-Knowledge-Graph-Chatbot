INTENT_PROMPT = """
Classify the user request into one of the following intents:

add
inquire
update
delete

User request:
{input}

Return only the intent.
"""


CYPHER_GENERATION_PROMPT = """
You are a Neo4j Cypher expert.

Generate a Cypher query that satisfies the user request.

Graph structure examples:

(Person)-[:WORKS_AT]->(Company)
(Person)-[:LIVES_IN]->(City)

User request:
{input}

Return only the Cypher query.
"""