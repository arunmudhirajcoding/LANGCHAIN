from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
import os 
script_dir = os.path.dirname(os.path.abspath(__file__))
# load document
loader = PyPDFLoader(os.path.join(script_dir,'dl-curriculum.pdf'))

docs = loader.load()
text = """
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade  # Grade is a float (like 8.5 or 9.2)

    def get_details(self):
        return self.name"

    def is_passing(self):
        return self.grade >= 6.0


# Example usage
student1 = Student("Aarav", 20, 8.2)
print(student1.get_details())

if student1.is_passing():
    print("The student is passing.")
else:
    print("The student is not passing.")

"""

# define split 
splitter = CharacterTextSplitter(
    chunk_size=100, # chunks size (how many char)
    chunk_overlap=0, # how many char to overlap between chunks
    separator='__' # split chunks based on seperator without checking any meaning
)

# split the documents
result = splitter.split_text(text)
# result = splitter.split_documents(docs)
print(len(result))
print(result[1])
# print(result[1].page_content)