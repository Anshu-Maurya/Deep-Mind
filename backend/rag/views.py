import logging

from django.db import transaction
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from pypdf import PdfReader

from .generator import generate_answer
from .retrieval.retriever import search_documents

logger = logging.getLogger(__name__)


@api_view(["POST"])
def ask_question(request):
    question = request.data.get("question")
    if not isinstance(question, str) or not question.strip():
        return Response(
            {"error": "Please provide a non-empty question."},
            status=status.HTTP_400_BAD_REQUEST,
        )

    clean_question = question.strip()

    try:
        results = search_documents(clean_question)
    except Exception as error:
        logger.exception("Document search failed.")
        return Response(
            {"error": "Document search failed.", "details": str(error)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    if not results:
        return Response({
            "question": clean_question,
            "answer": "I could not find relevant information for this question in the Indian Constitution PDF.",
            "source_document": None,
            "page_number": None,
            "relevance": None,
            "sources": [],
        })

    context = "\n\n".join(
        f"Source: {item['metadata'].get('document_name', 'indian_constitution.pdf')}, "
        f"Page: {item['metadata'].get('page_number', 'unknown')}\n{item['text']}"
        for item in results
    )

    try:
        answer = generate_answer(clean_question, context)
    except ValueError as error:
        return Response(
            {"error": str(error)},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
    except Exception as error:
        logger.exception("Gemini failed to generate an answer.")
        error_code = getattr(error, "code", None)
        if error_code == 503:
            message = "Gemini is temporarily busy. Please try again in a moment."
        elif error_code == 429:
            message = "Gemini rate limit reached. Please try again shortly."
        elif error_code in {401, 403}:
            message = "Gemini API key was rejected. Check GEMINI_API_KEY."
        else:
            message = f"Gemini request failed ({type(error).__name__})."
        return Response({"error": message}, status=status.HTTP_502_BAD_GATEWAY)

    top = results[0]
    top_meta = top["metadata"]

    return Response({
        "question": clean_question,
        "answer": answer,
        "source_document": top_meta.get("document_name"),
        "page_number": top_meta.get("page_number"),
        "relevance": top.get("relevance"),
        "sources": [
            {
                "document_name": item["metadata"].get("document_name"),
                "topic": item["metadata"].get("topic"),
                "page_number": item["metadata"].get("page_number"),
                "relevance": item.get("relevance"),
                "text": item["text"],
            }
            for item in results
        ],
    })
