package com.fusion.knowledge.core

import com.fusion.knowledge.model.KnowledgeFact
import com.fusion.knowledge.model.KnowledgeRelation

interface KnowledgeRepository {
    suspend fun addFact(fact: KnowledgeFact)
    suspend fun findFacts(query: String, limit: Int = 20): List<KnowledgeFact>
    suspend fun addRelation(relation: KnowledgeRelation)
    suspend fun hasImageHash(sha256: String): Boolean
}
