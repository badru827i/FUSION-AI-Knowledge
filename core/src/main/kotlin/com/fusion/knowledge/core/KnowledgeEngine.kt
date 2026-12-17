package com.fusion.knowledge.core

import com.fusion.knowledge.model.KnowledgeFact

class KnowledgeEngine(private val repository: KnowledgeRepository) {
    suspend fun ingest(fact: KnowledgeFact): IngestResult {
        require(fact.predicate.isNotBlank())
        require(fact.objectValue.isNotBlank())
        repository.addFact(fact)
        return IngestResult(
            accepted = true,
            factId = fact.id,
            reviewRequired = fact.status == "candidate"
        )
    }

    suspend fun search(query: String, limit: Int = 20): List<KnowledgeFact> {
        require(query.isNotBlank())
        require(limit in 1..100)
        return repository.findFacts(query.trim(), limit)
    }
}

data class IngestResult(
    val accepted: Boolean,
    val factId: String,
    val reviewRequired: Boolean
)
