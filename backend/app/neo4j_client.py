# backend/app/neo4j_client.py
from neo4j import GraphDatabase
import os

NEO4J_URL = os.getenv('NEO4J_URL', 'bolt://neo4j:7687')
NEO4J_USER = os.getenv('NEO4J_USER', 'neo4j')
NEO4J_PASSWORD = os.getenv('NEO4J_PASSWORD', 'password')

driver = GraphDatabase.driver(NEO4J_URL, auth=(NEO4J_USER, NEO4J_PASSWORD))

def write_paper_to_neo4j(paper_id:int, metadata:dict):
    with driver.session() as session:
        session.run(
            "MERGE (p:Paper {id:$id}) "
            "SET p.title=$title, p.abstract=$abstract, p.pmcid=$pmcid, p.doi=$doi, p.year=$year",
            id=paper_id, title=metadata.get('title'), abstract=metadata.get('abstract'),
            pmcid=metadata.get('pmcid'), doi=metadata.get('doi'), year=metadata.get('year')
        )

def get_related_experiments(paper_id:int):
    with driver.session() as session:
        res = session.run(
            "MATCH (p:Paper {id:$id})-[:DESCRIBES_EXPERIMENT]->(e:Experiment)-[r]->(o) "
            "RETURN e, r, o LIMIT 50",
            id=paper_id
        )
        return [record.data() for record in res]
