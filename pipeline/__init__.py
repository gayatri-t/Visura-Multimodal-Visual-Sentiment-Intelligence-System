"""
Pipeline Layer
--------------
Transforms raw product data into fused multimodal embeddings.
Text → SBERT  |  Image → CLIP  |  Fused → [text_emb || image_emb || delta]
"""
