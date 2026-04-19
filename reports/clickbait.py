# -*- coding: utf-8 -*-
from .base import BaseReport


class ClickbaitReport(BaseReport):

    def generate(self, data):

        filtered = []  
        
        for row in data:

            
            if row["ctr"] > 15 and row["retention_rate"] < 40:
                filtered.append(row)

       
        sorted_rows = sorted(
            filtered,
            key=lambda x: x["ctr"],
            reverse=True
        )

        return [
            {
                "title": row["title"],
                "ctr": row["ctr"],
                "retention_rate": row["retention_rate"],
            }
            for row in sorted_rows
        ]
