import json
import xml.etree.ElementTree as ET
import os


class Exporter:

    def save_json(self, data, filename):
        os.makedirs("results", exist_ok=True)
        path = os.path.join("results", filename)

        normalized = [
            {k: (float(v) if hasattr(v, "quantize") else v) for k, v in row.items()}
            for row in data
        ]

        with open(path, "w", encoding="utf-8") as f:
            json.dump(normalized, f, indent=2, ensure_ascii=False)

    def save_xml(self, data, filename):
        os.makedirs("results", exist_ok=True)
        path = os.path.join("results", filename)

        root = ET.Element("results")

        for row in data:
            item = ET.SubElement(root, "row")
            for k, v in row.items():
                ET.SubElement(item, k).text = str(v)

        tree = ET.ElementTree(root)
        tree.write(path, encoding="utf-8", xml_declaration=True)
