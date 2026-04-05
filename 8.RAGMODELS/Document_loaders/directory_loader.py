from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path='books', # directory path
    glob='*.pdf', # type to loading file
    loader_cls=PyPDFLoader # type of loader
)

# docs = loader.load()
docs = loader.lazy_load()
print(len(docs))