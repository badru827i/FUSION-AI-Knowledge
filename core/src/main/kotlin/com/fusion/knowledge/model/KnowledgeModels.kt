package com.fusion.knowledge.model

data class KnowledgeFact(
    val id: String,
    val subjectId: String?,
    val predicate: String,
    val objectValue: String,
    val confidence: Float = 0.5f,
    val status: String = "candidate",
    val sourceUri: String? = null,
    val capturedAt: Long
) {
    init {
        require(id.isNotBlank())
        require(predicate.isNotBlank())
        require(objectValue.isNotBlank())
        require(confidence in 0f..1f)
    }
}

data class KnowledgeEntity(
    val id: String,
    val label: String,
    val type: String,
    val description: String? = null
)

data class KnowledgeRelation(
    val id: String,
    val fromEntityId: String,
    val relationType: String,
    val toEntityId: String,
    val confidence: Float = 0.5f
) {
    init {
        require(confidence in 0f..1f)
    }
}

data class ImageAsset(
    val id: String,
    val sha256: String,
    val originalUri: String,
    val compressedUri: String? = null,
    val thumbnailUri: String? = null,
    val width: Int? = null,
    val height: Int? = null,
    val byteSize: Long? = null
)
