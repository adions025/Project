#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = 'adions025@gmail.com'

"""
    Global modules
"""
import json

"""
    Api modules
"""
from src.globals import deco

"""
    Tools Modules
"""
from restutil.result import ResOperationType as resType
from restutil.result import ResData


class SubsequencesReadMapper:
    """
    Mapper for transforming MongoDB documents into domain-level representations.

    This mapper belongs to the Infrastructure layer and is responsible for:
      - Deserializing 'subSequences' from JSON string to Python list
      - Deriving the 'sequence' field (last subsequence)
      - Returning a clean dictionary ready for higher layers
    """

    @deco.try_log
    async def entity_to_domain(self, doc: dict) -> ResData:
        """
        Converts a MongoDB document into a domain-ready dictionary.
        Args:
            doc (dict): Raw MongoDB document with serialized 'subSequences'
        Returns:
            ResData: Wrapper with parsed subsequences and derived 'sequence'
        """
        result = ResData()

        if not doc or "subSequences" not in doc:
            result.add_result(message="Invalid document", res_type=resType.ERROR)
            return result

        try:
            parsed = json.loads(doc["subSequences"])
        except Exception as e:
            result.add_result(message=f"Error parsing JSON: {str(e)}", res_type=resType.ERROR)
            return result

        result.content = {
            "subSequences": parsed,
            "sequence": parsed[-1] if parsed else []
        }
        return result

    @deco.try_log
    async def entities_to_domain_list(self, docs: list[dict]) -> ResData:
        """
        Converts a list of MongoDB documents into a list of domain-ready dictionaries.
        Internally calls `entity_to_domain` for each document.

        Args:
            docs (list[dict]): List of MongoDB documents (each with 'subSequences' serialized)

        Returns:
            ResData: Wrapper containing the list of mapped domain entities
        """
        result = ResData()

        if not docs:
            result.add_result(message="No documents", res_type=resType.WARNING)
            return result

        parsed_list = []
        for d in docs:
            mapped = await self.entity_to_domain(d)
            if not mapped.has_errors:
                parsed_list.append(mapped.content)

        if not parsed_list:
            result.add_result(message="No valid subsequences mapped", res_type=resType.WARNING)
            return result

        result.content = parsed_list
        result.add_result(message="Documents mapped successfully", res_type=resType.SUCCESS)
        return result
