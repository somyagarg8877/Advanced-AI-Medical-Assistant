import os
import xml.etree.ElementTree as ET

medical_data = []

dataset_path = "data/MedQuAD-master"

for root, dirs, files in os.walk(dataset_path):

    for file in files:

        if file.endswith(".xml"):

            filepath = os.path.join(root, file)

            try:

                tree = ET.parse(filepath)
                root_xml = tree.getroot()

                qa_pairs = root_xml.findall(".//QAPair")

                for pair in qa_pairs:

                    q = pair.find("Question")
                    a = pair.find("Answer")

                    question = ""
                    answer = ""

                    if q is not None and q.text:
                        question = q.text.strip()

                    if a is not None and a.text:
                        answer = a.text.strip()

                    if question != "" and answer != "":
                        medical_data.append({
                            "question": question,
                            "answer": answer
                        })

            except Exception as e:
                print(e)

print("Total Records:", len(medical_data))
print(medical_data[0])
print(medical_data[1])
print(medical_data[2])