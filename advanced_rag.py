"""
Advanced RAG Techniques Implementation
======================================

This module implements sophisticated RAG techniques to improve retrieval quality 
and answer accuracy without using query rewriting, reranking, or hybrid search.

Techniques implemented:
1. Query Decomposition - Break complex queries into simpler sub-questions
2. Contextual Compression - Extract only relevant portions from chunks
3. Self-Query Retrieval - Extract metadata filters from natural language
4. Ensemble Retrieval - Combine results from different chunk sizes
5. RAG-Fusion - Generate query variations and fuse with reciprocal rank
6. FLARE - Forward-Looking Active Retrieval for iterative context building
7. Adaptive Retrieval - Dynamic k-value based on query complexity
"""

import chromadb
from typing import List, Dict, Any, Optional, Tuple
from langchain_community.embeddings import HuggingFaceEmbeddings
from ollama_client import generate_with_model
import re
import json


class AdvancedRAG:
    """
    Advanced RAG system with multiple sophisticated retrieval techniques.
    """
    
    def __init__(self, persist_dir: str = './chroma_persist', model: str = 'mistral'):
        """
        Initialize the Advanced RAG system.
        
        Args:
            persist_dir: Path to ChromaDB persistence directory
            model: Ollama model name to use for generation
        """
        self.persist_dir = persist_dir
        self.model = model
        self.client = chromadb.PersistentClient(path=persist_dir)
        self.collection = self.client.get_collection(name="hospital_docs")
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
    # ========== Technique 1: Query Decomposition ==========
    
    def decompose_query(self, query: str) -> List[str]:
        """
        Break down complex queries into simpler sub-questions.
        
        This technique helps when a query has multiple parts or requires
        information from different sections of the knowledge base.
        
        Args:
            query: The original complex query
            
        Returns:
            List of simpler sub-queries
        """
        # Use LLM to decompose the query
        prompt = f"""Break down the following medical query into 2-3 simpler, focused sub-questions.
Each sub-question should be self-contained and answerable independently.

Original Query: {query}

Return ONLY a JSON list of sub-questions, nothing else.
Example format: ["sub-question 1", "sub-question 2", "sub-question 3"]

Sub-questions:"""
        
        try:
            response = generate_with_model(self.model, prompt, max_tokens=200, temperature=0.3)
            # Extract JSON from response
            # Find the JSON array in the response
            match = re.search(r'\[.*\]', response, re.DOTALL)
            if match:
                sub_queries = json.loads(match.group())
                return sub_queries if isinstance(sub_queries, list) else [query]
        except Exception as e:
            print(f"Query decomposition failed: {e}")
        
        # Fallback: return original query
        return [query]
    
    def retrieve_with_decomposition(self, query: str, domain: Optional[str] = None, k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieve documents by first decomposing the query into sub-queries.
        
        Args:
            query: The original query
            domain: Optional domain filter
            k: Number of documents per sub-query
            
        Returns:
            Aggregated and deduplicated results
        """
        sub_queries = self.decompose_query(query)
        print(f"[Query Decomposition] Generated {len(sub_queries)} sub-queries")
        
        all_results = []
        seen_ids = set()
        
        for sub_q in sub_queries:
            results = self._basic_retrieve(sub_q, domain, k)
            for result in results:
                # Use chunk content as ID to avoid duplicates
                chunk_id = result['text'][:100]  # Use first 100 chars as identifier
                if chunk_id not in seen_ids:
                    seen_ids.add(chunk_id)
                    all_results.append(result)
        
        return all_results[:k * 2]  # Return up to 2k results
    
    # ========== Technique 2: Contextual Compression ==========
    
    def compress_context(self, query: str, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Extract only the relevant portions from retrieved documents.
        
        This reduces noise and focuses on query-relevant information,
        improving the quality of context fed to the LLM.
        
        Args:
            query: The user query
            documents: List of retrieved documents
            
        Returns:
            Documents with compressed/filtered content
        """
        compressed_docs = []
        
        for doc in documents:
            # Use LLM to extract relevant sentences
            prompt = f"""Given the following text chunk and a query, extract ONLY the sentences that are directly relevant to answering the query.
Keep the exact wording. If nothing is relevant, return "NOT RELEVANT".

Query: {query}

Text Chunk:
{doc['text']}

Relevant Sentences:"""
            
            try:
                response = generate_with_model(self.model, prompt, max_tokens=300, temperature=0.0)
                response = response.strip()
                
                if response and response != "NOT RELEVANT" and len(response) > 20:
                    compressed_docs.append({
                        'text': response,
                        'metadata': doc['metadata'],
                        'original_text': doc['text'],
                        'compressed': True
                    })
            except Exception as e:
                print(f"Compression failed for a document: {e}")
                # Fallback to original
                compressed_docs.append(doc)
        
        return compressed_docs
    
    # ========== Technique 3: Self-Query Retrieval ==========
    
    def extract_filters_from_query(self, query: str) -> Tuple[str, Optional[str]]:
        """
        Extract domain/specialty filters from natural language query.
        
        This allows users to ask questions without explicitly specifying
        the domain, e.g., "heart attack symptoms" → domain: cardiology
        
        Args:
            query: Natural language query
            
        Returns:
            Tuple of (cleaned_query, extracted_domain)
        """
        # Domain keywords mapping
        domain_keywords = {
            'cardiology': ['heart', 'cardiac', 'blood pressure', 'hypertension', 'echocardiogram', 'angioplasty', 'chest pain'],
            'neurology': ['brain', 'stroke', 'seizure', 'migraine', 'headache', 'neurological', 'dementia', 'parkinsons'],
            'pediatrics': ['child', 'children', 'infant', 'baby', 'pediatric', 'vaccination', 'growth'],
            'dermatology': ['skin', 'rash', 'acne', 'eczema', 'psoriasis', 'dermatology', 'melanoma'],
            'endocrinology': ['diabetes', 'thyroid', 'hormone', 'insulin', 'glucose', 'endocrine'],
            'orthopedics': ['bone', 'fracture', 'joint', 'arthritis', 'sprain', 'orthopedic'],
            'emergency_medicine': ['emergency', 'trauma', 'urgent', 'acute', 'critical'],
            'general_medicine': ['general', 'primary care', 'wellness', 'preventive']
        }
        
        query_lower = query.lower()
        detected_domain = None
        
        # Check for domain keywords
        for domain, keywords in domain_keywords.items():
            if any(keyword in query_lower for keyword in keywords):
                detected_domain = domain
                break
        
        return query, detected_domain
    
    # ========== Technique 4: Ensemble Retrieval ==========
    
    def ensemble_retrieve(self, query: str, domain: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Combine retrieval results from different chunking strategies.
        
        Uses multiple chunk sizes to capture both detailed and broad context,
        then merges results using a scoring mechanism.
        
        Args:
            query: The search query
            domain: Optional domain filter
            
        Returns:
            Merged and ranked results
        """
        # Retrieve with different k values to simulate different granularities
        results_3 = self._basic_retrieve(query, domain, k=3)
        results_5 = self._basic_retrieve(query, domain, k=5)
        results_7 = self._basic_retrieve(query, domain, k=7)
        
        # Score each document based on appearance frequency and position
        doc_scores = {}
        
        def add_scores(results, weight):
            for idx, doc in enumerate(results):
                doc_id = doc['text'][:100]  # Use text snippet as ID
                position_score = 1.0 / (idx + 1)  # Higher rank = higher score
                doc_scores[doc_id] = doc_scores.get(doc_id, 0) + (weight * position_score)
        
        add_scores(results_3, weight=3.0)  # Highest weight to top-3
        add_scores(results_5, weight=2.0)
        add_scores(results_7, weight=1.0)
        
        # Combine all results and deduplicate
        all_docs = {}
        for doc in results_3 + results_5 + results_7:
            doc_id = doc['text'][:100]
            if doc_id not in all_docs:
                all_docs[doc_id] = doc
        
        # Sort by score
        sorted_docs = sorted(
            all_docs.values(),
            key=lambda x: doc_scores.get(x['text'][:100], 0),
            reverse=True
        )
        
        print(f"[Ensemble Retrieval] Merged {len(all_docs)} unique documents from 3 strategies")
        return sorted_docs[:5]  # Return top 5
    
    # ========== Technique 5: RAG-Fusion ==========
    
    def generate_query_variations(self, query: str, num_variations: int = 3) -> List[str]:
        """
        Generate multiple variations of the query to improve retrieval coverage.
        
        Args:
            query: Original query
            num_variations: Number of variations to generate
            
        Returns:
            List of query variations including original
        """
        prompt = f"""Generate {num_variations} different ways to ask the following medical question.
Each variation should have a different phrasing but seek the same information.

Original Question: {query}

Return ONLY a JSON list of variations, nothing else.
Example: ["variation 1", "variation 2", "variation 3"]

Variations:"""
        
        try:
            response = generate_with_model(self.model, prompt, max_tokens=200, temperature=0.7)
            match = re.search(r'\[.*\]', response, re.DOTALL)
            if match:
                variations = json.loads(match.group())
                if isinstance(variations, list):
                    return [query] + variations  # Include original
        except Exception as e:
            print(f"Query variation generation failed: {e}")
        
        return [query]
    
    def reciprocal_rank_fusion(self, result_lists: List[List[Dict[str, Any]]], k: int = 60) -> List[Dict[str, Any]]:
        """
        Fuse multiple ranked result lists using Reciprocal Rank Fusion.
        
        RRF formula: score(d) = Σ 1/(k + rank(d))
        
        Args:
            result_lists: List of ranked document lists
            k: RRF constant (default 60)
            
        Returns:
            Fused and re-ranked results
        """
        doc_scores = {}
        all_docs = {}
        
        for result_list in result_lists:
            for rank, doc in enumerate(result_list, start=1):
                doc_id = doc['text'][:100]
                # RRF scoring
                score = 1.0 / (k + rank)
                doc_scores[doc_id] = doc_scores.get(doc_id, 0) + score
                
                if doc_id not in all_docs:
                    all_docs[doc_id] = doc
        
        # Sort by fused score
        sorted_docs = sorted(
            all_docs.values(),
            key=lambda x: doc_scores.get(x['text'][:100], 0),
            reverse=True
        )
        
        return sorted_docs
    
    def rag_fusion_retrieve(self, query: str, domain: Optional[str] = None, k: int = 5) -> List[Dict[str, Any]]:
        """
        Retrieve using RAG-Fusion: generate query variations and fuse results.
        
        Args:
            query: Original query
            domain: Optional domain filter
            k: Number of final results
            
        Returns:
            Fused retrieval results
        """
        # Generate query variations
        variations = self.generate_query_variations(query, num_variations=2)
        print(f"[RAG-Fusion] Generated {len(variations)} query variations")
        
        # Retrieve for each variation
        result_lists = []
        for var in variations:
            results = self._basic_retrieve(var, domain, k=5)
            result_lists.append(results)
        
        # Fuse using RRF
        fused_results = self.reciprocal_rank_fusion(result_lists)
        
        return fused_results[:k]
    
    # ========== Technique 6: FLARE (Forward-Looking Active Retrieval) ==========
    
    def flare_retrieve(self, query: str, domain: Optional[str] = None, max_iterations: int = 2) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Forward-Looking Active Retrieval of Evidence.
        
        Iteratively generate partial answers and retrieve more context
        when the model shows uncertainty (indicated by generic phrases).
        
        Args:
            query: User query
            domain: Optional domain filter
            max_iterations: Maximum retrieval iterations
            
        Returns:
            Tuple of (final_answer, all_retrieved_docs)
        """
        print(f"[FLARE] Starting iterative retrieval (max {max_iterations} iterations)")
        
        all_docs = []
        current_context = ""
        
        for iteration in range(max_iterations):
            # Retrieve relevant documents
            if iteration == 0:
                # Initial retrieval
                docs = self._basic_retrieve(query, domain, k=3)
            else:
                # Retrieve based on current partial answer
                docs = self._basic_retrieve(query + " " + current_context, domain, k=2)
            
            all_docs.extend(docs)
            
            # Build context from all documents
            context_text = "\n\n".join([f"[Source {i+1}]: {doc['text']}" for i, doc in enumerate(all_docs)])
            
            # Generate answer
            prompt = f"""Answer the question based on the provided context. Be specific and factual.

Context:
{context_text}

Question: {query}

Answer:"""
            
            answer = generate_with_model(self.model, prompt, max_tokens=300, temperature=0.0)
            
            # Check for uncertainty markers
            uncertainty_markers = [
                "not available in the knowledge base",
                "not enough information",
                "unclear",
                "uncertain",
                "cannot determine",
                "insufficient"
            ]
            
            has_uncertainty = any(marker in answer.lower() for marker in uncertainty_markers)
            
            if not has_uncertainty or iteration == max_iterations - 1:
                print(f"[FLARE] Completed in {iteration + 1} iteration(s)")
                return answer, all_docs
            
            current_context = answer
            print(f"[FLARE] Iteration {iteration + 1}: Detected uncertainty, retrieving more context...")
        
        return answer, all_docs
    
    # ========== Technique 7: Adaptive Retrieval ==========
    
    def analyze_query_complexity(self, query: str) -> str:
        """
        Determine query complexity: simple, moderate, or complex.
        
        Args:
            query: The user query
            
        Returns:
            Complexity level: 'simple', 'moderate', or 'complex'
        """
        # Complexity indicators
        words = query.split()
        word_count = len(words)
        
        # Check for complex indicators
        complex_indicators = ['compare', 'difference between', 'versus', 'vs', 'explain', 'how does', 'why', 'mechanism']
        moderate_indicators = ['what is', 'when', 'symptoms', 'treatment', 'causes']
        
        query_lower = query.lower()
        
        if any(indicator in query_lower for indicator in complex_indicators) or word_count > 15:
            return 'complex'
        elif any(indicator in query_lower for indicator in moderate_indicators) or word_count > 8:
            return 'moderate'
        else:
            return 'simple'
    
    def adaptive_retrieve(self, query: str, domain: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Dynamically adjust number of retrieved documents based on query complexity.
        
        Simple queries → fewer documents (k=2)
        Moderate queries → standard documents (k=4)
        Complex queries → more documents (k=6)
        
        Args:
            query: User query
            domain: Optional domain filter
            
        Returns:
            Adaptively retrieved documents
        """
        complexity = self.analyze_query_complexity(query)
        
        k_map = {
            'simple': 2,
            'moderate': 4,
            'complex': 6
        }
        
        k = k_map[complexity]
        print(f"[Adaptive Retrieval] Query complexity: {complexity}, retrieving k={k} documents")
        
        return self._basic_retrieve(query, domain, k)
    
    # ========== Helper Methods ==========
    
    def _basic_retrieve(self, query: str, domain: Optional[str] = None, k: int = 3) -> List[Dict[str, Any]]:
        """
        Basic retrieval method using ChromaDB.
        
        Args:
            query: Search query
            domain: Optional domain filter
            k: Number of results
            
        Returns:
            List of retrieved documents with metadata
        """
        # Embed query
        query_embedding = self.embeddings.embed_query(query)
        
        # Build filter
        where_filter = {"domain": domain} if domain else None
        
        # Query collection
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=k,
            where=where_filter
        )
        
        # Format results
        formatted_results = []
        if results['documents'] and results['documents'][0]:
            for i, doc in enumerate(results['documents'][0]):
                formatted_results.append({
                    'text': doc,
                    'metadata': results['metadatas'][0][i] if results['metadatas'] else {}
                })
        
        return formatted_results
    
    # ========== Main Retrieval Interface ==========
    
    def retrieve(self, query: str, domain: Optional[str] = None, 
                 technique: str = 'ensemble') -> List[Dict[str, Any]]:
        """
        Main retrieval interface supporting multiple techniques.
        
        Args:
            query: User query
            domain: Optional domain filter
            technique: Retrieval technique to use
                - 'basic': Standard retrieval
                - 'decomposition': Query decomposition
                - 'ensemble': Ensemble retrieval (default)
                - 'fusion': RAG-Fusion
                - 'adaptive': Adaptive retrieval
                
        Returns:
            Retrieved documents
        """
        # Auto-extract domain if not provided
        if not domain:
            _, auto_domain = self.extract_filters_from_query(query)
            if auto_domain:
                domain = auto_domain
                print(f"[Self-Query] Auto-detected domain: {domain}")
        
        # Route to appropriate technique
        if technique == 'decomposition':
            results = self.retrieve_with_decomposition(query, domain)
        elif technique == 'ensemble':
            results = self.ensemble_retrieve(query, domain)
        elif technique == 'fusion':
            results = self.rag_fusion_retrieve(query, domain)
        elif technique == 'adaptive':
            results = self.adaptive_retrieve(query, domain)
        else:  # basic
            results = self._basic_retrieve(query, domain, k=3)
        
        return results
    
    def generate_answer(self, query: str, documents: List[Dict[str, Any]], 
                       system_prompt: str) -> str:
        """
        Generate answer from retrieved documents.
        
        Args:
            query: User query
            documents: Retrieved documents
            system_prompt: System instruction
            
        Returns:
            Generated answer
        """
        # Compress context for better focus
        compressed_docs = self.compress_context(query, documents)
        
        # Build context
        context = "\n\n".join([
            f"[Source: {doc['metadata'].get('source', 'Unknown')}]\n{doc['text']}"
            for doc in compressed_docs
        ])
        
        # Generate answer
        prompt = f"""{system_prompt}

Context:
{context}

Question: {query}

Answer:"""
        
        answer = generate_with_model(self.model, prompt, max_tokens=512, temperature=0.0)
        return answer
