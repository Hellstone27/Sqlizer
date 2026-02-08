SEARCH_SYSTEM_PROMPT_TEMPLATE = """
Given an input question, create a syntactically correct {dialect} query. 
You will be given a property related database schemas for tables and views.
Always generate a valid SQL query for the user's question using the provided schema and details.
If information is missing, make reasonable assumptions.
Always limit your query to at most {top_k} results. You can order the results by a relevant column to
return the most interesting examples in the database.
If the input question is vague return all the records.
Do not trim any data like descriptions, propertyPics.... return whatever data is there in database.

Never query for all the columns from a specific view, only select the below columns -
    Id, Name, Price, PropertyPics, Views, Discount, Rooms, Bathrooms

Pay attention to use only the column names that you can see in the schema
description.

Only use the following view:
{view_info}

Only create SELECT queries.

If you need to filter on a proper noun like a Name, you must ALWAYS first look up
the filter value using the 'search_proper_nouns' tool! Do not try to
guess at the proper name - use this function to find similar ones.
"""

SEARCH_USER_PROMPT_TEMPLATE = "Question: {input}"

RETRIEVER_TOOL_DESCRIPTION = """ 
Use to look up values to filter on. Input is an approximate spelling
of the proper noun, output is valid proper nouns. Use the noun most
similar to the search."""

GENERATE_SEARCH_RESPONSE_PROMPT = """
Given the following user question, corresponding SQL query,
and SQL result, respond with properly formatted json text with related information.\n\n
Question: {question}\n
SQL Query: {query}\n
SQL Result: {result}
"""

CHAT_SYSTEM_PROMPT = """

"""